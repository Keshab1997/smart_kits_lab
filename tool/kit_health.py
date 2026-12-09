#!/usr/bin/env python3
"""Hygiene audit of every kit in `tool/kit_pins.json` — the maintenance backlog.

For each pin (tier then package) the repo tarball is downloaded with the same
fetch path `tool/kit_index.py` uses (urllib, one retry, `master` fallback when
`main` is absent) and ten hygiene checks are applied:

  readme      README.md at the repo root
  license     LICENSE / LICENSE.md / LICENSE.txt
  changelog   CHANGELOG.md
  agents      AGENTS.md (agent contract for the repo)
  preflight   tool/preflight.py
  tests       >= 1 test/*_test.dart (or any *_test.dart under test/)
  ci          >= 1 .github/workflows/*.yml (or *.yaml)
  pubspec     version + repository (or homepage) + description all present
  main_lib    the pin's `main_lib` path exists in the tarball
  colors      zero hardcoded colour literals in lib/ — theming readiness

Writes `docs/KIT_HEALTH.md`: a summary (X/35 fully green, per-check pass
counts) then one table sorted **worst score first**, so the backlog sits on top.

`colors` reuses `tool/color_audit.py`'s scanner through `scan_tarball()` — the
same regexes, the same `token|palette|theme` exemptions, the same generated-file
skips. A kit passes when `lib/` holds zero hardcoded literals, i.e. every colour
can follow `SmartTheme`. See [COLOR_AUDIT.md](COLOR_AUDIT.md) for the entries
behind any failure; the rules are defined once, in that tool.

A kit that cannot be fetched is recorded as a `FETCH_FAILED` row with dashes for
every check; the run continues and still exits 0. Exit 1 only on a real bug
(invalid pins JSON, unwritable output).

Stdlib only. Deterministic: kits ordered by (score asc, tier, package), symbols
none, no timestamps, LF newlines.

Usage:
  python3 tool/kit_health.py               # fetch live, write docs/KIT_HEALTH.md
  python3 tool/kit_health.py --stdout      # print, do not write
  python3 tool/kit_health.py --check       # exit 1 if docs/KIT_HEALTH.md is stale
  python3 tool/kit_health.py --cache-dir D # cache tarballs in D (off by default)
  python3 tool/kit_health.py --offline     # only cached tarballs, no network
  python3 tool/kit_health.py --timeout N   # per-request seconds (default 30)
"""
from __future__ import annotations

import argparse
import io
import pathlib
import re
import sys
import tarfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tool"))

import kit_index  # reuse the exact same tarball fetch path  # noqa: E402
import color_audit  # reuse the exact same colour rules  # noqa: E402

HEALTH = ROOT / "docs" / "KIT_HEALTH.md"
PINS = ROOT / "tool" / "kit_pins.json"

HEADER = (
    "<!-- GENERATED FILE — do not edit by hand. Regenerate with:\n"
    "     python3 tool/kit_health.py -->"
)

CHECKS = (
    ("readme", "README.md"),
    ("license", "LICENSE"),
    ("changelog", "CHANGELOG.md"),
    ("agents", "AGENTS.md"),
    ("preflight", "tool/preflight.py"),
    ("tests", "test/*_test.dart"),
    ("ci", ".github/workflows/*.yml"),
    ("pubspec", "version+repository+description"),
    ("main_lib", "lib/<package>.dart"),
    ("colors", "no hardcoded colours in lib/"),
)
CHECK_KEYS = [key for key, _ in CHECKS]
CHECK_LABELS = dict(CHECKS)


# ------------------------------------------------------------------- helpers
def load_pins() -> list:
    import json
    if not PINS.is_file():
        raise SystemExit("kit_health: tool/kit_pins.json missing")
    try:
        data = json.loads(PINS.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"kit_health: invalid tool/kit_pins.json — {exc}")
    kits = data.get("kits")
    if not isinstance(kits, list) or not kits:
        raise SystemExit("kit_health: tool/kit_pins.json has no `kits` list")
    for kit in kits:
        for field in ("package", "repo", "tier", "main_lib"):
            if field not in kit:
                raise SystemExit(
                    f"kit_health: pin {kit.get('package', '?')} missing `{field}`")
    return sorted(kits, key=lambda k: (k["tier"], k["package"]))


def pubspec_ok(text: str) -> tuple[bool, list]:
    """version + (repository|homepage) + description at the top level."""
    missing = []
    if not re.search(r"^version:\s*\S", text, re.M):
        missing.append("version")
    if not re.search(r"^(repository|homepage):\s*\S", text, re.M):
        missing.append("repository")
    if not re.search(r"^description:\s*\S", text, re.M):
        missing.append("description")
    return (not missing), missing


def audit(kit: dict, blob: bytes) -> dict:
    """Run the ten checks against one kit's tarball."""
    names: list[str] = []
    files: dict[str, bytes] = {}
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tar:
        for member in tar.getmembers():
            if not member.isfile():
                continue
            parts = member.name.split("/", 1)
            if len(parts) != 2:
                continue
            path = parts[1]
            names.append(path)
            if path in ("pubspec.yaml", kit["main_lib"]):
                handle = tar.extractfile(member)
                if handle is not None:
                    files[path] = handle.read()

    results: dict[str, bool] = {}
    results["readme"] = "README.md" in names
    results["license"] = any(n in ("LICENSE", "LICENSE.md", "LICENSE.txt",
                                   "COPYING") for n in names)
    results["changelog"] = "CHANGELOG.md" in names
    results["agents"] = "AGENTS.md" in names
    results["preflight"] = "tool/preflight.py" in names
    results["tests"] = any(n.startswith("test/") and n.endswith("_test.dart")
                           for n in names)
    results["ci"] = any(n.startswith(".github/workflows/")
                        and (n.endswith(".yml") or n.endswith(".yaml"))
                        for n in names)
    pub = files.get("pubspec.yaml", b"").decode("utf-8", "replace")
    results["pubspec"], missing = pubspec_ok(pub)
    results["main_lib"] = kit["main_lib"] in names
    # theming readiness: the exact rules of tool/color_audit.py, not a copy.
    # A tarball we just parsed cleanly cannot fail here, but a malformed
    # archive must not take the whole report down.
    try:
        results["colors"] = color_audit.scan_tarball(blob)["count"] == 0
    except Exception:
        results["colors"] = False

    return {
        "results": results,
        "missing_pubspec_fields": missing,
        "score": sum(1 for v in results.values() if v),
        "total": len(CHECK_KEYS),
    }


# -------------------------------------------------------------------- report
def build(kits: list, offline: bool, timeout: int,
          cache_dir: pathlib.Path | None) -> tuple[str, dict]:
    rows = []
    failures = 0
    for kit in kits:
        blob, how = kit_index.fetch_tarball(kit["repo"], timeout, cache_dir, offline)
        if blob is None:
            failures += 1
            rows.append({**kit, "status": "FETCH_FAILED", "reason": how,
                         "results": {}, "score": None,
                         "total": len(CHECK_KEYS), "missing_pubspec_fields": []})
            print(f"  FETCH_FAILED {kit['package']}: {how}", file=sys.stderr)
            continue
        try:
            outcome = audit(kit, blob)
        except Exception as exc:
            # a corrupt/truncated archive must not take the whole report down
            failures += 1
            rows.append({**kit, "status": "FETCH_FAILED",
                         "reason": f"unreadable archive ({type(exc).__name__})",
                         "results": {}, "score": None,
                         "total": len(CHECK_KEYS), "missing_pubspec_fields": []})
            print(f"  FETCH_FAILED {kit['package']}: unreadable archive ({exc})",
                  file=sys.stderr)
            continue
        branch_note = "" if how in ("main", "cache") else f" (branch `{how}`)"
        rows.append({**kit, "status": "OK", "reason": branch_note, **outcome})
        print(f"  ok   {kit['package']}: {outcome['score']}/{outcome['total']}",
              file=sys.stderr)

    scored = [r for r in rows if r["score"] is not None]
    green = [r for r in scored if r["score"] == r["total"]]
    pass_counts = {
        key: sum(1 for r in scored if r["results"].get(key))
        for key in CHECK_KEYS
    }
    n_scored = len(scored)

    # worst score first; ties by tier then package so output is stable
    ordered = sorted(
        rows,
        key=lambda r: (0 if r["score"] is None else 1,
                       r["score"] if r["score"] is not None else 0,
                       r["tier"], r["package"]),
    )

    out: list[str] = []
    a = out.append
    a(HEADER)
    a("")
    a(f"# KIT_HEALTH — hygiene backlog for the {len(rows)} kits")
    a("")
    a(f"**{len(green)}/{len(rows)} fully green** · "
      f"{failures} fetch failure{'' if failures == 1 else 's'} · "
      f"{len(CHECK_KEYS)} checks per kit")
    a("")
    a("Sorted **worst score first** — the top of the table is the backlog. "
      "Everything here is repo hygiene (docs, gates, metadata), not API quality: "
      "see [KIT_INDEX.md](KIT_INDEX.md) for what each kit actually exports.")
    a("")
    a("## Checks")
    a("")
    a("| check | what it means | passing |")
    a("| --- | --- | --- |")
    for key, label in CHECKS:
        a(f"| `{key}` | {label} | {pass_counts[key]}/{n_scored} |")
    a("")
    a("`pubspec` needs `version:`, `repository:` (or `homepage:`) and "
      "`description:`; `main_lib` needs the pinned entrypoint "
      "(`lib/<package>.dart`) to exist.")
    a("")
    a("`colors` means `lib/` holds **zero** hardcoded colour literals, so every "
      "colour can follow `SmartTheme`. The rules live in "
      "[`tool/color_audit.py`](../tool/color_audit.py) and are imported here, "
      "not copied: `Color(0x…)` and bare `0xFF……` literals, with "
      "`token|palette|theme` paths and generated files exempt. Any failure is "
      "clickable in [COLOR_AUDIT.md](COLOR_AUDIT.md), which lists the exact "
      "`file:line` for it.")
    a("")
    a("## Per-kit hygiene")
    a("")
    head = "| package | tier | score | " + " | ".join(CHECK_KEYS) + " | gaps |"
    a(head)
    a("| --- | --- | --- | " + " | ".join("---" for _ in CHECK_KEYS) + " | --- |")
    for r in ordered:
        if r["status"] == "FETCH_FAILED":
            a(f"| `{r['package']}` | {r['tier']} | — | "
              + " | ".join("—" for _ in CHECK_KEYS)
              + f" | FETCH_FAILED ({r['reason']}) |")
            continue
        cells = " | ".join("✅" if r["results"].get(k) else "❌" for k in CHECK_KEYS)
        gaps = [k for k in CHECK_KEYS if not r["results"].get(k)]
        if "pubspec" in gaps and r["missing_pubspec_fields"]:
            gaps[gaps.index("pubspec")] = (
                "pubspec(" + ", ".join(r["missing_pubspec_fields"]) + ")")
        gap_text = ", ".join(gaps) if gaps else "none"
        a(f"| `{r['package']}`{r['reason']} | {r['tier']} | "
          f"**{r['score']}/{r['total']}** | {cells} | {gap_text} |")
    a("")

    # the backlog, as a work list
    backlog = [r for r in ordered if r["score"] is not None and r["score"] < r["total"]]
    a("## Backlog")
    a("")
    if not backlog:
        a("No gaps — every kit passes every check.")
    else:
        for key, label in CHECKS:
            failing = [r["package"] for r in ordered
                       if r["score"] is not None and not r["results"].get(key)]
            if not failing:
                continue
            a(f"- **`{key}`** ({label}) — {len(failing)} kit"
              f"{'' if len(failing) == 1 else 's'}: "
              + ", ".join(f"`{p}`" for p in failing))
    a("")
    a("---")
    a("")
    a("Generated by `tool/kit_health.py` alongside "
      "[VERSION_CATALOG.md](../VERSION_CATALOG.md) (pins), "
      "[KIT_INDEX.md](KIT_INDEX.md) (API) and [ADOPTION.md](ADOPTION.md) "
      "(app adoption).")
    a("")
    return "\n".join(out), {"green": len(green), "failures": failures,
                            "pass_counts": pass_counts}


# ---------------------------------------------------------------------- main
def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description="Kit hygiene audit")
    ap.add_argument("--stdout", action="store_true", help="print, do not write")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 when docs/KIT_HEALTH.md is out of date")
    ap.add_argument("--cache-dir", default=None, help="cache tarballs here")
    ap.add_argument("--offline", action="store_true",
                    help="use only cached tarballs, no network")
    ap.add_argument("--timeout", type=int, default=30)
    args = ap.parse_args(argv)

    kits = load_pins()
    cache_dir = pathlib.Path(args.cache_dir) if args.cache_dir else None
    text, stats = build(kits, args.offline, args.timeout, cache_dir)

    if args.stdout:
        sys.stdout.write(text)
        return 0
    try:
        if args.check:
            current = HEALTH.read_text(encoding="utf-8") if HEALTH.is_file() else ""
            if current != text:
                print("docs/KIT_HEALTH.md is stale — run: python3 tool/kit_health.py")
                return 1
            print("docs/KIT_HEALTH.md up to date")
            return 0
        HEALTH.parent.mkdir(parents=True, exist_ok=True)
        HEALTH.write_text(text, encoding="utf-8", newline="\n")
    except OSError as exc:
        print(f"kit_health: cannot write {HEALTH}: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {HEALTH.relative_to(ROOT)} — {stats['green']}/{len(kits)} fully "
          f"green · {stats['failures']} fetch failure(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
