#!/usr/bin/env python3
"""Adoption auditor for smart_kits_lab.

Scans every real Flutter app listed in tool/app_inventory.json, fetches its
pubspec from
https://raw.githubusercontent.com/Keshab1997/<repo>/<branch>/<pubspec path>,
and classifies each Keshab1997 git dependency against tool/kit_pins.json:

  tier-1 pin              -> migrates to smart_core
  tier-2 pin              -> stays direct
  ai_key_hub (Keshab1997) -> hub client — keep direct  (infrastructure, not a kit)
  unknown Keshab1997 dep  -> unknown — candidate pin
  any other dependency    -> ignored

`Keshab1997/ai_key_hub` is infrastructure, not a kit: it ships a subdirectory
package (`path: client_dart`, package `ai_key_hub_client`) and is never
re-exported by `smart_core`. It is classified as its own bucket so it is never
reported as an unvetted "candidate pin".

Writes docs/ADOPTION.md: one summary line, then a per-app section with the kit
deps found, a verdict, and a ready-to-paste pubspec snippet.

An app entry may list `pubspecs: [...]` for apps whose Flutter package lives in
a subdirectory (monorepos): every listed path is fetched and the kit deps are
unioned, so a nested app is never reported as `NO_PUBSPEC`. Omitting the key
means the root `pubspec.yaml`.

Verbatim pubspec snippets are only emitted for apps whose pubspec was actually
fetched — there is no guessing.

Stdlib only. Deterministic: inventory order, no timestamps, LF newlines.

Exit 0 = run completed (NO_PUBSPEC / UNREACHABLE verdicts are data, not errors).
Exit 1 = real bug: invalid pins/inventory JSON, or unwritable output.

Usage:
  python3 tool/adoption_report.py             # fetch live, write docs/ADOPTION.md
  python3 tool/adoption_report.py --offline   # replay cached fetches (no network)
  python3 tool/adoption_report.py --stdout    # print, do not write
  python3 tool/adoption_report.py --check     # exit 1 if docs/ADOPTION.md is stale
  python3 tool/adoption_report.py --cache-dir DIR   # cache location (default .adoption_cache/)
  python3 tool/adoption_report.py --timeout N       # per-request seconds (default 20)
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PINS = ROOT / "tool" / "kit_pins.json"
INVENTORY = ROOT / "tool" / "app_inventory.json"
REPORT = ROOT / "docs" / "ADOPTION.md"
CACHE = ROOT / ".adoption_cache"

RAW = ("https://raw.githubusercontent.com/Keshab1997/{repo}/{branch}/{path}")
DEFAULT_PUBSPEC = "pubspec.yaml"

HEADER = (
    "<!-- GENERATED FILE — do not edit by hand. Regenerate with:\n"
    "     python3 tool/adoption_report.py -->"
)
SOURCE = "tool/app_inventory.json"

# verdicts
MIGRATED = "MIGRATED"        # app already depends on the smart_core umbrella
READY = "SMART_CORE_READY"
TIER2_ONLY = "TIER2_ONLY"
NO_KITS = "NO_KITS"
NO_PUBSPEC = "NO_PUBSPEC"
UNREACHABLE = "UNREACHABLE"
ORDER = (MIGRATED, READY, TIER2_ONLY, NO_KITS, NO_PUBSPEC, UNREACHABLE)

# any of these in a resolved dependency body means the umbrella is in place
UMBRELLA_MARKERS = ("smart_core", "smart_kits_lab")

# Infrastructure repos that are deliberately NOT kits: never pinned, never
# re-exported, always kept as a direct dependency. Keyed by repo name.
KEEP_DIRECT_REPOS = {
    "ai_key_hub": "hub client — keep direct",
}
KEEP_DIRECT_ACTION = "hub client — keep direct"

MAX_FETCH_ERRORS = 3          # consecutive hard failures -> stop hammering the network
UNREACHABLE_CACHE_TTL = 900   # seconds a cached failure stays valid in --offline runs


# ------------------------------------------------------------------- loading
def load_json(path: pathlib.Path, what: str):
    if not path.is_file():
        raise SystemExit(f"adoption_report: {what} missing: {path.relative_to(ROOT)}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"adoption_report: invalid {what} JSON — {exc}")


def load_pins() -> dict:
    data = load_json(PINS, "tools/kit_pins.json")
    kits = data.get("kits")
    if not isinstance(kits, list) or not kits:
        raise SystemExit("adoption_report: tool/kit_pins.json has no `kits` list")
    by_package, tier1, tier2 = {}, set(), set()
    for kit in kits:
        for field in ("package", "repo", "tier"):
            if field not in kit:
                raise SystemExit(
                    f"adoption_report: pin {kit.get('package', '?')} missing `{field}`"
                )
        by_package[kit["package"]] = kit
        (tier1 if kit["tier"] == 1 else tier2).add(kit["package"])
    return {"by_package": by_package, "tier1": tier1, "tier2": tier2,
            "tier1_missing_versions": sorted(
                k["package"] for k in kits if k["tier"] == 1 and "version" not in k
            )}


def load_inventory() -> list:
    data = load_json(INVENTORY, "tool/app_inventory.json")
    apps = data.get("apps")
    if not isinstance(apps, list) or not apps:
        raise SystemExit("adoption_report: tool/app_inventory.json has no `apps` list")
    out = []
    for i, app in enumerate(apps):
        if not isinstance(app, dict) or not str(app.get("repo", "")).strip():
            raise SystemExit(f"adoption_report: inventory entry #{i} has no `repo`")
        raw_paths = app.get("pubspecs", DEFAULT_PUBSPEC)
        if isinstance(raw_paths, str):
            raw_paths = [raw_paths]
        if not isinstance(raw_paths, list) or not raw_paths:
            raise SystemExit(
                f"adoption_report: inventory entry #{i} ({app['repo']}) has an "
                "empty `pubspecs`"
            )
        paths = []
        for raw_path in raw_paths:
            path = str(raw_path).strip().lstrip("/")
            if not path or ".." in path.split("/"):
                raise SystemExit(
                    f"adoption_report: inventory entry #{i} ({app['repo']}) has "
                    f"an invalid pubspec path: {raw_path!r}"
                )
            if path not in paths:
                paths.append(path)
        out.append({"repo": str(app["repo"]).strip(),
                    "branch": str(app.get("branch") or "main").strip(),
                    "pubspecs": paths})
    return out


# -------------------------------------------------------------------- fetch
def _http_get(url: str, timeout: int) -> tuple[int, str]:
    """(status, body). status 0 = network/timeout failure."""
    req = urllib.request.Request(
        url, headers={"User-Agent": "smart_kits_lab-adoption-auditor"}
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, ""
    except Exception:
        return 0, ""


def cache_stem(repo: str, branch: str, path: str) -> str:
    """Cache filename stem for one (repo, branch, pubspec path) fetch."""
    if path == DEFAULT_PUBSPEC:
        return f"{repo}@{branch}"                      # legacy root-pubspec key
    return f"{repo}@{branch}__{path.replace('/', '_')}"


def fetch_pubspec(repo: str, branch: str, timeout: int, cache_dir: pathlib.Path,
                  use_cache: bool, offline: bool,
                  path: str = DEFAULT_PUBSPEC) -> tuple[str, str]:
    """Returns (status, body) with status in {ok, 404, error}."""
    stem = cache_stem(repo, branch, path)
    cache_file = cache_dir / f"{stem}.pubspec.yaml"
    if use_cache and offline:
        if cache_file.is_file():
            return "ok", cache_file.read_text(encoding="utf-8", errors="replace")
        dead = cache_dir / f"{stem}.error"
        if dead.is_file():
            return "404" if dead.read_text().startswith("404") else "error", ""
        return "error", ""

    url = RAW.format(repo=repo, branch=branch, path=path)
    status, body = _http_get(url, timeout)
    if status == 0:
        time.sleep(1.0)                                    # one retry only
        status, body = _http_get(url, timeout)

    if status == 200:
        if use_cache:
            cache_dir.mkdir(parents=True, exist_ok=True)
            cache_file.write_text(body, encoding="utf-8", newline="\n")
        return "ok", body

    if use_cache:
        cache_dir.mkdir(parents=True, exist_ok=True)
        cache_dir.joinpath(f"{stem}.error").write_text(
            f"{status} {int(time.time())}\n", encoding="utf-8"
        )
    return ("404" if status == 404 else "error"), ""


# ------------------------------------------------------------ pubspec parsing
def _strip_comment(line: str) -> str:
    """Drop a trailing `# ...` comment that is not inside quotes."""
    out, quote = [], None
    for ch in line:
        if quote:
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "#":
            break
        out.append(ch)
    return "".join(out).rstrip()


KEY_LINE = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):(.*)$")


def parse_dependencies(text: str, section: str = "dependencies") -> dict:
    """{name: {key: value}} for every entry directly under `section:`.

    Nested mappings are flattened at any depth, so both

        kit:
          git:
            url: https://github.com/Keshab1997/kit.git
            ref: main

    and the one-line `git: https://...` form land as
    {"git": "", "url": ..., "ref": ...} / {"git": "https://..."}.

    Only 2-space-indented names are treated as dependencies; deeper keys belong
    to the dependency body, and `path`/`sdk` overrides stay with their parent.
    """
    blocks: dict[str, list] = {}
    active, current = False, None
    for raw_line in text.splitlines():
        line = _strip_comment(raw_line).rstrip()
        if not line.strip():
            continue
        m = KEY_LINE.match(line)
        indent = len(m.group(1)) if m else 0
        if indent == 0:
            current = None
            active = line.split(":", 1)[0].strip() == section
            continue
        if not active:
            continue
        if indent == 2 and m:
            current = m.group(2)
            blocks[current] = [m.group(3).strip()]
            continue
        if current is not None and indent >= 4:
            blocks[current].append(line.strip())

    deps: dict[str, dict] = {}
    for name, lines in blocks.items():
        spec: dict[str, str] = {}
        for i, ln in enumerate(lines):
            m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):(.*)$", ln)
            if m:
                key, val = m.group(1), m.group(2).strip().strip("'\"")
                if key not in spec:
                    spec[key] = val
            elif i == 0 and ln:
                spec["__value__"] = ln.strip("'\"")
        deps[name] = spec
    return deps


GIT_URL = re.compile(
    r"github\.com[/:](?P<owner>[A-Za-z0-9_.\-]+)/(?P<repo>[A-Za-z0-9_.\-]+?)(?:\.git)?/?$"
)


def parse_github_url(url: str) -> tuple[str, str] | None:
    url = url.strip().strip("'\"")
    m = GIT_URL.search(url)
    if not m:
        return None
    return m.group("owner"), m.group("repo")


# ------------------------------------------------------------- classification
def umbrella_dep(deps: dict) -> str:
    """Name of the smart_core dependency if this pubspec already has one."""
    for name, spec in deps.items():
        if name == "smart_core":
            return name
        joined = " ".join(v for v in spec.values() if v)
        if any(marker in joined for marker in UMBRELLA_MARKERS) and "git" in spec:
            return name
    return ""


def classify(body: str, pins: dict) -> dict:
    deps = parse_dependencies(body)
    found: dict[str, dict] = {}
    umbrella = umbrella_dep(deps)
    for name, spec in deps.items():
        if name == umbrella:
            continue                              # the umbrella is not a kit dep
        blobs = [v for k, v in spec.items() if v]
        joined = "\n".join(blobs)
        if "git:" not in joined and "git" not in spec:
            continue
        url = spec.get("url") or spec.get("git") or spec.get("__value__", "")
        parsed = parse_github_url(url) if url else None
        if parsed and parsed[0] == "Keshab1997":
            repo_name = parsed[1]
        elif name in pins["by_package"]:
            repo_name = name                          # key matches pin, url shaped oddly
        elif parsed:
            continue                                  # third-party git host/owner: ignored
        else:
            continue

        if repo_name in KEEP_DIRECT_REPOS:
            bucket, pin = "keep_direct", None
        elif repo_name in pins["tier1"]:
            bucket, pin = "tier1", pins["by_package"][repo_name]
        elif repo_name in pins["tier2"]:
            bucket, pin = "tier2", pins["by_package"][repo_name]
        else:
            bucket, pin = "unknown", None
        found[name] = {
            "dep": name,
            "repo": f"Keshab1997/{repo_name}",
            "bucket": bucket,
            "version": (pin or {}).get("version"),
            "ref": spec.get("ref") or spec.get("tag") or spec.get("branch") or "main",
            "path": spec.get("path"),
        }
    return found


def snippet_for(app: dict, found: dict) -> list:
    t1 = [f for f in found.values() if f["bucket"] == "tier1"]
    unk = [f for f in found.values() if f["bucket"] == "unknown"]
    keep = [f for f in found.values() if f["bucket"] == "keep_direct"]
    lines = ["```yaml", "dependencies:", "  smart_core:"]
    if app.get("is_lab_app"):
        lines.append("    path: smart_core")
    else:
        lines += ["    git:",
                  "      url: https://github.com/Keshab1997/smart_kits_lab.git",
                  "      path: smart_core"]
    lines += ["```", ""]

    if not t1:
        lines.append("No individual kit dependency block to delete — the "
                     "`smart_core` line above is additive.")
        return lines

    lines.append(f"Delete these {len(t1)} Tier-1 "
                 f"block{'' if len(t1) == 1 else 's'} (now covered by `smart_core`):")
    lines += ["", "```yaml"]
    for f in sorted(t1, key=lambda f: f["dep"]):
        lines.append(f"  {f['dep']}:  # {f['repo']}")
    lines.append("```")
    if unk:
        lines += ["", f"Keep these {len(unk)} unverified Keshab1997 "
                  f"dep{'' if len(unk) == 1 else 's'} — not in `tool/kit_pins.json`, "
                  "so no `smart_core` equivalent exists yet:"]
        lines += ["", "```yaml"]
        for f in sorted(unk, key=lambda f: f["dep"]):
            suffix = f" (path: {f['path']})" if f.get("path") else ""
            lines.append(f"  {f['dep']}:  # {f['repo']}{suffix}")
        lines.append("```")
    if keep:
        lines += ["", f"Keep {len(keep)} hub-client "
                  f"dep{'' if len(keep) == 1 else 's'} as-is — infrastructure, "
                  "not a kit; `smart_core` never re-exports it:"]
        lines += ["", "```yaml"]
        for f in sorted(keep, key=lambda f: f["dep"]):
            suffix = f" (path: {f['path']})" if f.get("path") else ""
            lines.append(f"  {f['dep']}:  # {f['repo']}{suffix} — {KEEP_DIRECT_ACTION}")
        lines.append("```")
    return lines


# ------------------------------------------------------------------ the report
def build_rows(apps: list, pins: dict, results: dict) -> list:
    """One classified row per app, merging every pubspec the app declares."""
    rows = []
    for app in apps:
        r = results[app["repo"]]
        fetches = r.get("fetches") or []
        paths = [f["path"] for f in fetches]
        if r["status"] in (NO_PUBSPEC, "404"):
            listed = ", ".join(f"`{p_}`" for p_ in paths) or "`pubspec.yaml`"
            rows.append({**app, "verdict": NO_PUBSPEC, "found": {}, "scanned": [],
                         "note": f"No pubspec at any listed path (HTTP 404): "
                                 f"{listed}."})
            continue
        if r["status"] == "error":
            rows.append({**app, "verdict": UNREACHABLE, "found": {}, "scanned": [],
                         "note": "fetch failed twice (network error or timeout)."})
            continue
        # Monorepos keep the Flutter app in a subdirectory: scan every declared
        # pubspec and union the kit deps (first sighting wins).
        umbrella, found = "", {}
        scanned = []
        for f in fetches:
            if f["status"] != "ok":
                continue
            scanned.append(f["path"])
            umbrella = umbrella or umbrella_dep(parse_dependencies(f["body"]))
            for name, spec in classify(f["body"], pins).items():
                found.setdefault(name, {**spec, "pubspec": f["path"]})
        t1 = [f for f in found.values() if f["bucket"] == "tier1"]
        t2 = [f for f in found.values() if f["bucket"] == "tier2"]
        unk = [f for f in found.values() if f["bucket"] == "unknown"]
        keep = [f for f in found.values() if f["bucket"] == "keep_direct"]
        if umbrella:
            verdict = MIGRATED
            note = (f"Already on `{umbrella}` — "
                    f"{len(t1)} leftover Tier-1 kit dep"
                    f"{'' if len(t1) == 1 else 's'}"
                    + (", safe to delete" if t1 else "") + ".")
        else:
            # A "keep direct" dep is settled infrastructure, not a missing pin:
            # it must not drag an app into TIER2_ONLY or look like a gap.
            verdict = READY if t1 else (
                TIER2_ONLY if (t2 or keep) else NO_KITS)
            note = ""
            if not found:
                where = ", ".join(f"`{p_}`" for p_ in scanned) or "pubspecs"
                note = f"No Keshab1997 kit git dependency in {where}."
            elif unk and not t1:
                note = "Only unknown Keshab1997 deps — pin them first " \
                       "(`tool/kit_pins.json`)."
            elif keep and not t1 and not t2:
                note = ("Infrastructure only: "
                        + ", ".join(f"`{f['dep']}` ({f['repo']})" for f in keep)
                        + " — kept direct by design, nothing to migrate.")
        rows.append({**app, "verdict": verdict, "found": found, "umbrella": umbrella,
                     "t1": t1, "t2": t2, "unk": unk, "keep": keep, "note": note,
                     "scanned": scanned})
    return rows


def build_report(rows: list, pins: dict) -> str:
    """Render docs/ADOPTION.md from classified rows."""
    fetchable = [r for r in rows if r["verdict"] not in (NO_PUBSPEC, UNREACHABLE)]
    migrated = [r for r in rows if r["verdict"] == MIGRATED]
    ready = [r for r in rows if r["verdict"] == READY]
    t2only = [r for r in rows if r["verdict"] == TIER2_ONLY]

    out: list[str] = []
    a = out.append
    a(HEADER)
    a("")
    a("# ADOPTION — kit → `smart_core` migration status")
    a("")
    a(f"Fetchable **{len(fetchable)}/{len(rows)}** · migrated "
      f"**{len(migrated)}** · smart_core-ready **{len(ready)}** · "
      f"tier2-only **{len(t2only)}**")
    a("")
    a(f"Scanned from `{SOURCE}` · classified against `tool/kit_pins.json` "
      f"({len(pins['tier1'])} Tier-1 + {len(pins['tier2'])} Tier-2 pins) · "
      "step-by-step instructions in [MIGRATION.md](MIGRATION.md).")
    a("")

    # scoreboard
    a("## Scoreboard")
    a("")
    a("| app | branch | verdict | on smart_core | kit deps left | tier-1 | "
      "tier-2 | unknown | keep direct |")
    a("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for r in rows:
        left = len(r.get("t1", [])) + len(r.get("t2", [])) + len(r.get("unk", []))
        a(f"| `{r['repo']}` | `{r['branch']}` | **{r['verdict']}** | "
          f"{'yes' if r.get('umbrella') else '–'} | {left} | "
          f"{len(r.get('t1', []))} | {len(r.get('t2', []))} | "
          f"{len(r.get('unk', []))} | {len(r.get('keep', []))} |")
    a("")
    a("Verdicts: `MIGRATED` already depends on the `smart_core` umbrella "
      "(remaining kit deps shown in *kit deps left*) · `SMART_CORE_READY` ≥1 "
      "Tier-1 dep · `TIER2_ONLY` only Tier-2 / keep-direct Keshab1997 deps · "
      "`NO_KITS` pubspec has no kit dep · `NO_PUBSPEC` HTTP 404 at every "
      "declared path · `UNREACHABLE` network failure after one retry.")
    a("")
    a("Apps that keep their Flutter package in a subdirectory declare it in "
      "`tool/app_inventory.json` (`pubspecs: [...]`), so monorepos are scanned "
      "at the right path instead of being reported as `NO_PUBSPEC`.")
    a("")
    a("Dependency buckets: **migrates to smart_core** (Tier-1 pin) · **stays "
      "direct** (Tier-2 pin) · **hub client — keep direct** — "
      "`https://github.com/Keshab1997/ai_key_hub.git` (package "
      "`ai_key_hub_client`, a subdirectory package): infrastructure, never "
      "pinned and never re-exported by `smart_core`, so it always stays a "
      "direct dependency and is *not* a missing pin · **unknown — candidate "
      "pin** (any other Keshab1997 git dep not in `tool/kit_pins.json`).")
    a("")
    a("`ai_key_hub` supersedes `admin_api_key_manager` for admin/API keys; the "
      "latter stays a Tier-2 pin for apps that still use it.")
    a("")

    # per-app sections, inventory order
    a("## Per-app detail")
    a("")
    for r in rows:
        a(f"### `{r['repo']}` — **{r['verdict']}**")
        a("")
        scanned = r.get("scanned") or []
        for path in scanned:
            a(f"`{RAW.format(repo=r['repo'], branch=r['branch'], path=path)}`")
            a("")
        if r.get("note"):
            a(f"_{r['note']}_")
            a("")
        found = r.get("found") or {}
        multi = len(scanned) > 1
        if found:
            extra = " pubspec |" if multi else ""
            a(f"| package | source | action | ref |{extra}")
            a(f"| --- | --- | --- | --- |{' --- |' if multi else ''}")
            action = {"tier1": "migrates to smart_core",
                      "tier2": "stays direct",
                      "keep_direct": KEEP_DIRECT_ACTION,
                      "unknown": "unknown — candidate pin"}
            for f in sorted(found.values(), key=lambda f: f["dep"]):
                path = f" (`{f['path']}`)" if f.get("path") else ""
                where = f" `{f['pubspec']}` |" if multi else ""
                a(f"| `{f['dep']}` | `{f['repo']}`{path} | {action[f['bucket']]} | "
                  f"`{f['ref']}` |{where}")
            a("")
        if r["verdict"] == MIGRATED:
            a("Nothing to paste — the umbrella is already a dependency. "
              "Remaining kit deps above still resolve directly (Tier-2 keeps "
              "them for native setup; leftover Tier-1 entries can be deleted).")
            a("")
        if r["verdict"] in (READY, TIER2_ONLY) and (
                r.get("t1") or r.get("t2")):
            out.extend(snippet_for(r, found))
            a("")
    a("---")
    a("")
    a("Generated by `tool/adoption_report.py` — re-run it after any app bumps a kit. "
      "For each `SMART_CORE_READY` app: run `python3 tool/migrate_app.py "
      "--repo-dir <checkout>` (or paste the snippet over its kit git deps), "
      "delete the listed blocks, rewrite imports to "
      "`package:smart_core/smart_core.dart`, then `flutter pub get`.")
    a("")
    return "\n".join(out)


# ---------------------------------------------------------------------- main
def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description="Audit kit adoption across apps")
    ap.add_argument("--offline", action="store_true",
                    help="replay cached fetches, no network")
    ap.add_argument("--stdout", action="store_true", help="print, do not write")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 when docs/ADOPTION.md is out of date")
    ap.add_argument("--cache-dir", default=str(CACHE))
    ap.add_argument("--no-cache", action="store_true", help="do not read/write cache")
    ap.add_argument("--timeout", type=int, default=20)
    args = ap.parse_args(argv)

    pins = load_pins()
    apps = load_inventory()
    cache_dir = pathlib.Path(args.cache_dir)
    use_cache = not args.no_cache

    results: dict[str, dict] = {}
    hard_fail = 0
    for app in apps:
        if hard_fail >= MAX_FETCH_ERRORS:
            results[app["repo"]] = {
                "status": "error",
                "fetches": [{"path": p_, "status": "error", "body": ""}
                            for p_ in app["pubspecs"]],
            }
            print(f"  ! {app['repo']}: skipped (network down)", file=sys.stderr)
            continue
        fetches = []
        for path in app["pubspecs"]:
            status, body = fetch_pubspec(app["repo"], app["branch"], args.timeout,
                                         cache_dir, use_cache, args.offline,
                                         path=path)
            fetches.append({"path": path, "status": status, "body": body})
            hard_fail = hard_fail + 1 if status == "error" else 0
            print(f"  {'ok  ' if status == 'ok' else status:4s} {app['repo']}"
                  f"@{app['branch']}/{path}", file=sys.stderr)
        ok = [f for f in fetches if f["status"] == "ok"]
        if ok:
            overall = "ok"                            # any pubspec is enough
        elif any(f["status"] == "error" for f in fetches):
            overall = "error"
        else:
            overall = "404"
        results[app["repo"]] = {"status": overall, "fetches": fetches}

    rows = build_rows(apps, pins, results)
    text = build_report(rows, pins)

    if args.stdout:
        sys.stdout.write(text)
        return 0

    try:
        if args.check:
            current = REPORT.read_text(encoding="utf-8") if REPORT.is_file() else ""
            if current != text:
                print("docs/ADOPTION.md is stale — run: python3 tool/adoption_report.py")
                return 1
            print("docs/ADOPTION.md up to date")
            return 0
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(text, encoding="utf-8", newline="\n")
    except OSError as exc:
        print(f"adoption_report: cannot write {REPORT}: {exc}", file=sys.stderr)
        return 1

    counts = {v: 0 for v in ORDER}
    for row in rows:                        # verdicts come straight from the report
        counts[row["verdict"]] += 1
    summary = " · ".join(f"{v} {counts[v]}" for v in ORDER)
    print(f"wrote {REPORT.relative_to(ROOT)} — {len(apps)} apps · {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
