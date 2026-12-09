#!/usr/bin/env python3
"""Pin synchroniser — keeps `tool/kit_pins.json` honest against the live repos.

`gen_catalog.py --fetch` refreshes versions off `main` only, writes pins as a
side effect of a doc generator, and cannot tell you a repo moved to `master` or
lost its entrypoint. This tool is the explicit, auditable version:

For each pin (tier then package):

  branch     resolve the default branch — `main`, then `master` fallback
  pubspec    the branch serves a readable `pubspec.yaml`
  main_lib   the pin's `main_lib` (`lib/<package>.dart`) actually exists
  version    the pin's `version` field vs the live pubspec `version:`

Stale `version` fields are rewritten. The schema is untouched (same fields,
same order, sorted by tier then package, 2-space JSON, LF, trailing newline),
so `compat_check.py`'s `check_schema` stays clean. `branch` and `main_lib`
problems are *reported* but never silently "fixed" — they mean the pin is
wrong, which is a human decision.

After any rewrite the generated docs are refreshed with the project's own
generators so `VERSION_CATALOG.md` and `docs/KIT_INDEX.md` match the new pins;
`compat_check.py` (b) then passes instead of flagging a stale catalog.

A repo that cannot be fetched is reported (`FETCH_FAILED`) and left exactly as
pinned — offline trouble must never move a version. Exit 0 in that case: the
run is a report plus a sync, not a gate. Use `--check` for the gate.

Usage:
  python3 tool/update_kits.py               # sync versions, regen docs, exit 0
  python3 tool/update_kits.py --check       # no writes; exit 1 if any drift
  python3 tool/update_kits.py --no-docs     # rewrite pins, skip doc regen
  python3 tool/update_kits.py --timeout N   # per-request seconds (default 20)

`--check` exit codes: 0 clean (no version drift, branch/main_lib OK, docs
current) · 1 drift or pin problem found · 2 unusable pins file.

Stdlib only. Deterministic: a second run against an unchanged upstream writes
nothing and prints the same summary in the same order.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PINS = ROOT / "tool" / "kit_pins.json"

RAW = "https://raw.githubusercontent.com/{repo}/{branch}/{path}"
BRANCHES = ("main", "master")
PIN_FIELDS = ("package", "repo", "tier", "main_lib", "deps_class", "version")
VERSION_RE = re.compile(r"^version:\s*(\S+)", re.M)
USER_AGENT = "smart_kits_lab-pin-sync"


# --------------------------------------------------------------------- fetch
def fetch(repo: str, branch: str, path: str, timeout: int) -> str | None:
    """File text, or None on any failure. One retry; never raises."""
    url = RAW.format(repo=repo, branch=branch, path=path)
    last = "unreachable"
    for _attempt in range(2):
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None                       # a 404 is an answer, not an error
            last = f"HTTP {exc.code}"
        except Exception as exc:                  # timeout, DNS, TLS, reset
            last = type(exc).__name__
    print(f"  ! {repo}/{path}: {last}", file=sys.stderr)
    return None


def resolve_branch(repo: str, timeout: int) -> tuple[str | None, str]:
    """(branch, pubspec_text) for the first branch serving a pubspec."""
    for branch in BRANCHES:
        text = fetch(repo, branch, "pubspec.yaml", timeout)
        if text is not None:
            return branch, text
    return None, ""


# ---------------------------------------------------------------------- pins
def load_pins() -> dict:
    if not PINS.is_file():
        raise SystemExit("update_kits: tool/kit_pins.json missing")
    try:
        data = json.loads(PINS.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"update_kits: invalid tool/kit_pins.json — {exc}")
    kits = data.get("kits") if isinstance(data, dict) else None
    if not isinstance(kits, list) or not kits:
        raise SystemExit("update_kits: tool/kit_pins.json has no `kits` list")
    for kit in kits:
        for field in PIN_FIELDS:
            if field not in kit:
                raise SystemExit(
                    f"update_kits: pin {kit.get('package', '?')} missing `{field}`")
    return data


def serialise(data: dict) -> str:
    """Exactly the format the repo already uses: schema unchanged, stable order."""
    kits = sorted(data["kits"], key=lambda k: (k["tier"], k["package"]))
    ordered = [{field: kit[field] for field in PIN_FIELDS} for kit in kits]
    return json.dumps({"kits": ordered}, indent=2, ensure_ascii=False) + "\n"


# --------------------------------------------------------------------- audit
def inspect(kit: dict, timeout: int) -> dict:
    """Live view of one pin. `problem` is set when the pin itself is wrong."""
    branch, pubspec = resolve_branch(kit["repo"], timeout)
    row = {
        "package": kit["package"],
        "tier": kit["tier"],
        "pin_version": kit["version"],
        "branch": branch,
        "live_version": None,
        "main_lib_ok": None,
        "status": "OK",
        "problem": None,
    }
    if branch is None:
        row["status"] = "FETCH_FAILED"
        row["problem"] = "no main/master pubspec (left as pinned)"
        return row

    m = VERSION_RE.search(pubspec)
    row["live_version"] = m.group(1) if m else None
    if row["live_version"] is None:
        row["status"] = "NO_VERSION"
        row["problem"] = "pubspec has no `version:`"
    elif row["live_version"] != kit["version"]:
        row["status"] = "DRIFT"

    main_lib = fetch(kit["repo"], branch, kit["main_lib"], timeout)
    row["main_lib_ok"] = main_lib is not None
    if main_lib is None:
        row["problem"] = (row["problem"] + "; " if row["problem"] else "") + (
            f"`{kit['main_lib']}` missing on {branch}")
    return row


# ------------------------------------------------------------------- reports
def regenerate_docs(timeout: int) -> list:
    """Run the project's own generators so the docs match the rewritten pins."""
    done = []
    steps = (
        ("VERSION_CATALOG.md", ROOT / "tool" / "gen_catalog.py", []),
        ("docs/KIT_INDEX.md", ROOT / "tool" / "kit_index.py",
         ["--timeout", str(timeout)]),
    )
    for label, script, extra in steps:
        proc = subprocess.run([sys.executable, str(script), *extra],
                              cwd=str(ROOT), capture_output=True, text=True)
        if proc.returncode != 0:
            tail = (proc.stderr or proc.stdout).strip().splitlines()[-1:] or ["?"]
            print(f"  ! {label}: regeneration failed — {tail[0]}", file=sys.stderr)
            continue
        done.append(label)
        last = (proc.stdout or "").strip().splitlines()[-1:]
        if last:
            print(f"  {last[0]}")
    return done


def print_table(rows: list) -> None:
    width = max(len(r["package"]) for r in rows)
    for r in rows:
        live = r["live_version"] or "?"
        if r["status"] == "DRIFT":
            detail = f"{r['pin_version']} -> {live}"
        elif r["status"] == "FETCH_FAILED":
            detail = f"{r['pin_version']} (unreachable)"
        else:
            detail = f"{live}"
        flags = []
        if r["status"] != "OK" and r["status"] != "DRIFT":
            flags.append(r["status"])
        if r["main_lib_ok"] is False:
            flags.append("MAIN_LIB_MISSING")
        if r["branch"] == "master":
            flags.append("branch:master")
        note = ("  " + ", ".join(flags)) if flags else ""
        print(f"  {r['package']:<{width}}  {detail}{note}")


# ---------------------------------------------------------------------- main
def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description="Sync kit pins against live repos")
    ap.add_argument("--check", action="store_true",
                    help="no writes; exit 1 if any drift or pin problem exists")
    ap.add_argument("--no-docs", action="store_true",
                    help="rewrite pins but skip VERSION_CATALOG/KIT_INDEX regen")
    ap.add_argument("--timeout", type=int, default=20)
    args = ap.parse_args(argv)

    try:
        data = load_pins()
    except SystemExit as exc:
        print(exc, file=sys.stderr)
        return 2

    kits = sorted(data["kits"], key=lambda k: (k["tier"], k["package"]))
    print(f"checking {len(kits)} pins ...")
    rows = [inspect(kit, args.timeout) for kit in kits]
    print_table(rows)

    drifted = [r for r in rows if r["status"] == "DRIFT"]
    broken = [r for r in rows if r["problem"]]
    unreachable = [r for r in rows if r["status"] == "FETCH_FAILED"]
    current = [r for r in rows if r["status"] == "OK"]

    if args.check:
        clean_docs = True
        for script, label in ((ROOT / "tool" / "gen_catalog.py", "VERSION_CATALOG.md"),
                              (ROOT / "tool" / "kit_index.py", "docs/KIT_INDEX.md")):
            extra = ["--check"] + (["--timeout", str(args.timeout)]
                                   if script.name == "kit_index.py" else [])
            proc = subprocess.run([sys.executable, str(script), *extra],
                                  cwd=str(ROOT), capture_output=True, text=True)
            if proc.returncode != 0:
                clean_docs = False
                print(f"  stale: {label}", file=sys.stderr)
        print(f"update_kits --check: {len(drifted)} version drift · "
              f"{len(broken) - len(unreachable)} pin problem(s) · "
              f"{len(unreachable)} unreachable · "
              f"docs {'current' if clean_docs else 'STALE'}")
        if drifted:
            for r in drifted:
                print(f"  drift {r['package']}: {r['pin_version']} -> {r['live_version']}")
        for r in broken:
            if r["status"] != "FETCH_FAILED":
                print(f"  problem {r['package']}: {r['problem']}")
        if drifted or clean_docs is False or any(
                r["problem"] for r in broken if r["status"] != "FETCH_FAILED"):
            print("update_kits: DRIFT — run: python3 tool/update_kits.py")
            return 1
        print("update_kits: clean")
        return 0

    # ---- sync mode
    changed = 0
    for row in drifted:
        kit = next(k for k in data["kits"] if k["package"] == row["package"])
        kit["version"] = row["live_version"]
        changed += 1

    if changed:
        text = serialise(data)
        current_text = PINS.read_text(encoding="utf-8")
        if text != current_text:
            PINS.write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote tool/kit_pins.json — {changed} version sync(s)")
            if not args.no_docs:
                regenerate_docs(args.timeout)
        else:
            print("pins already byte-identical after sync (no write)")
    else:
        print("no version drift — tool/kit_pins.json untouched")

    print(f"update_kits: {changed} version sync"
          f"{'' if changed == 1 else 's'} · {len(current)} already current · "
          f"{len(unreachable)} unreachable · "
          f"{len(broken) - len(unreachable)} pin problem(s)")
    for r in broken:
        if r["status"] != "FETCH_FAILED":
            print(f"  ! {r['package']}: {r['problem']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
