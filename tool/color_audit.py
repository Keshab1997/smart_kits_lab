#!/usr/bin/env python3
"""Hardcoded-colour audit of every kit in `tool/kit_pins.json`.

A kit widget that bakes a colour into its source cannot follow `SmartTheme`:
light/dark switching, preset swaps and per-app brand overrides all bounce off a
literal. This tool finds those literals so they can be replaced with theme
tokens (`Theme.of(context).colorScheme.*`, `SmartTokens.*`, preset colours).

What is scanned
---------------
`lib/**.dart` of each pinned repo (only `lib/`, never `test/`, `example/` or
tooling). Two literal forms are counted, because they are the ones that
actually defeat theming:

  `Color(0x…)`      `Color(0xFF1D4ED8)`, `const Color(0x80FFFFFF)`
  `0xFF……`          a bare 8-digit alpha-hex literal assigned to a colour
                    (`final _shade = 0xFF101828;`, map/const tables)

`Color(0x…)` spans are matched first, so the hex inside them is not counted
twice. `Colors.red`-style named references are *not* counted as hardcoded
literals (they are a palette reference, not a baked value) and neither are
`Color.fromARGB`/`fromRGBO` calls — see "Scope" in the generated report.

Exclusions
----------
Any file whose path contains `token`, `palette` or `theme` (case-insensitive)
is skipped: a token/theme file exists precisely to hold raw hex, so flagging it
would be noise. `*.g.dart`, `*.freezed.dart` and `generated/**` are skipped as
generated code.

Behaviour
---------
One tarball per repo through `tool/kit_index.fetch_tarball` (same fetch path,
`main` → `master` fallback, one retry). A repo that cannot be fetched becomes a
`FETCH_FAILED` row and the run continues — this tool never crashes on network
trouble and always exits 0 (it is a report, not a gate).

Writes `docs/COLOR_AUDIT.md`: a summary, then per-kit counts sorted
**worst-first** (hardcoded literals descending, then tier, then package) and
the `file:line` entries for each kit. No timestamps, LF newlines, stable
ordering — two consecutive runs are byte-identical.

Stdlib only.

Usage:
  python3 tool/color_audit.py               # fetch live, write docs/COLOR_AUDIT.md
  python3 tool/color_audit.py --stdout      # print, do not write
  python3 tool/color_audit.py --check       # exit 1 if docs/COLOR_AUDIT.md is stale
  python3 tool/color_audit.py --cache-dir D # cache tarballs in D (off by default)
  python3 tool/color_audit.py --offline     # only cached tarballs, no network
  python3 tool/color_audit.py --timeout N   # per-request seconds (default 30)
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

AUDIT = ROOT / "docs" / "COLOR_AUDIT.md"
PINS = ROOT / "tool" / "kit_pins.json"

HEADER = (
    "<!-- GENERATED FILE — do not edit by hand. Regenerate with:\n"
    "     python3 tool/color_audit.py -->"
)

# a path segment containing any of these is a legitimate home for raw hex
EXCLUDE_PATH_TOKENS = ("token", "palette", "theme")
EXCLUDE_SUFFIXES = (".g.dart", ".freezed.dart")

# `Color(0xFF1D4ED8)`, `const Color(0x80FFFFFF)`, `Color( 0x000000 )`
COLOR_CALL = re.compile(
    r"\bColor\s*\(\s*0x([0-9A-Fa-f]{6,8})\s*\)"
)
# bare alpha-hex literal: 0xFF…… (8 digits, FF/Ff/Ff alpha pair)
BARE_ALPHA_HEX = re.compile(r"\b0x[Ff][Ff][0-9A-Fa-f]{6}\b")
# `0xffffffff` is also the classic 32-bit mask (FNV/CRC/hash code). A colour
# literal never takes part in bitwise arithmetic, so any of these on the line
# means the hex is an integer mask, not a colour.
BITWISE = re.compile(r"[&|^]|<<|>>")
COMMENT_LINE = re.compile(r"^\s*(///|//|\*|/\*)")


# ------------------------------------------------------------------- helpers
def load_pins() -> list:
    import json

    if not PINS.is_file():
        raise SystemExit("color_audit: tool/kit_pins.json missing")
    try:
        data = json.loads(PINS.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"color_audit: invalid tool/kit_pins.json — {exc}")
    kits = data.get("kits")
    if not isinstance(kits, list) or not kits:
        raise SystemExit("color_audit: tool/kit_pins.json has no `kits` list")
    for kit in kits:
        for field in ("package", "repo", "tier", "main_lib"):
            if field not in kit:
                raise SystemExit(
                    f"color_audit: pin {kit.get('package', '?')} missing `{field}`")
    return sorted(kits, key=lambda k: (k["tier"], k["package"]))


def is_excluded(path: str) -> bool:
    """Token/palette/theme files hold hex on purpose; generated code is not hand-fixed."""
    low = path.lower()
    if any(tok in low for tok in EXCLUDE_PATH_TOKENS):
        return True
    if low.startswith("lib/generated/") or "/generated/" in low:
        return True
    return any(low.endswith(suffix) for suffix in EXCLUDE_SUFFIXES)


def strip_line(text: str) -> str:
    """Drop a trailing `// …` comment so prose/doc examples are not counted."""
    idx = text.find("//")
    if idx == -1:
        return text
    # keep `https://` — no colour literal ever lives inside a URL, but be safe
    if idx > 0 and text[idx - 1] == ":":
        return text
    return text[:idx]


def scan_source(text: str) -> list:
    """[(lineno, literal, kind)] for one file, one entry per literal occurrence."""
    hits: list = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        if COMMENT_LINE.match(raw):
            continue                      # doc comment — prose, not code
        line = strip_line(raw)
        if not line.strip():
            continue
        covered: list = []
        for m in COLOR_CALL.finditer(line):
            hits.append((lineno, m.group(0).strip(), "Color(0x…)"))
            covered.append((m.start(), m.end()))
        if BITWISE.search(line):
            continue                      # `& 0xffffffff` is an integer mask
        for m in BARE_ALPHA_HEX.finditer(line):
            if any(start <= m.start() < end for start, end in covered):
                continue
            hits.append((lineno, m.group(0), "0xFF……"))
    return hits


def scan_tarball(blob: bytes) -> dict:
    """Scan one repo tarball: lib/**.dart only, exclusion rules applied.

    Shared entry point — `tool/kit_health.py` calls this for its `colors`
    check so the audit report and the hygiene gate can never drift apart.
    Returns `entries` (sorted, stable), `count`, `files_scanned` and
    `files_skipped`.
    """
    entries: list = []
    scanned = 0
    skipped = 0
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tar:
        members = [m for m in tar.getmembers()
                   if m.isfile() and m.name.count("/") >= 2]
        for member in members:
            path = member.name.split("/", 1)[1]   # strip the archive root dir
            if not (path.startswith("lib/") and path.endswith(".dart")):
                continue
            if is_excluded(path):
                skipped += 1
                continue
            handle = tar.extractfile(member)
            if handle is None:
                continue
            scanned += 1
            text = handle.read().decode("utf-8", "replace")
            for lineno, literal, kind in scan_source(text):
                entries.append({"path": path, "line": lineno,
                                "literal": literal, "kind": kind})
    # stable order: path, then line, then literal
    entries.sort(key=lambda e: (e["path"], e["line"], e["literal"]))
    return {"entries": entries, "count": len(entries),
            "files_scanned": scanned, "files_skipped": skipped}


def audit(kit: dict, blob: bytes) -> dict:
    """Per-kit wrapper kept for the report path (`kit` is unused by the scan)."""
    return scan_tarball(blob)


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
                         "entries": [], "count": None,
                         "files_scanned": 0, "files_skipped": 0})
            print(f"  FETCH_FAILED {kit['package']}: {how}", file=sys.stderr)
            continue
        outcome = audit(kit, blob)
        branch_note = "" if how in ("main", "cache") else f" (branch `{how}`)"
        rows.append({**kit, "status": "OK", "reason": branch_note, **outcome})
        print(f"  {kit['package']}: {outcome['count']} literal(s) in "
              f"{outcome['files_scanned']} file(s)", file=sys.stderr)

    scored = [r for r in rows if r["count"] is not None]
    total = sum(r["count"] for r in scored)
    clean = [r for r in scored if r["count"] == 0]
    scanned = sum(r["files_scanned"] for r in scored)
    skipped = sum(r["files_skipped"] for r in scored)

    # worst first: most literals, then tier, then package
    ordered = sorted(
        rows,
        key=lambda r: (r["count"] is not None,       # FETCH_FAILED last
                       -(r["count"] or 0),
                       r["tier"], r["package"]),
    )

    out: list[str] = []
    a = out.append
    a(HEADER)
    a("")
    a(f"# COLOR_AUDIT — hardcoded colours in the {len(rows)} kits")
    a("")
    a(f"**{total} hardcoded literal{'' if total == 1 else 's'}** across "
      f"`{len(scored)}` scanned kit{'' if len(scored) == 1 else 's'} · "
      f"**{len(clean)}/{len(rows)} clean** · "
      f"{failures} fetch failure{'' if failures == 1 else 's'}")
    a("")
    a("## What this checks")
    a("")
    a("A widget that bakes a colour into its source cannot follow `SmartTheme` — "
      "light/dark switching, preset swaps and per-app brand overrides all bounce "
      "off a literal. This audit scans `lib/**.dart` of every pinned kit for the "
      "two literal forms that defeat theming:")
    a("")
    a("| literal | example |")
    a("| --- | --- |")
    a("| `Color(0x…)` | `const Color(0xFF1D4ED8)`, `Color(0x80FFFFFF)` |")
    a("| bare `0xFF……` alpha-hex | `final _shade = 0xFF101828;` in a colour table |")
    a("")
    a("`Color(0x…)` spans are matched first, so the hex inside them is not "
      "counted twice. Replace a hit with a theme token "
      "(`Theme.of(context).colorScheme.primary`, `SmartTokens.*`) — or, if the "
      "value is genuinely brand data, move it into the kit's token file.")
    a("")
    a("## What is excluded")
    a("")
    a("Files whose path contains **`token`**, **`palette`** or **`theme`** "
      "(case-insensitive) are skipped: holding raw hex is their entire job, so "
      "flagging them would be pure noise. `*.g.dart`, `*.freezed.dart` and "
      "`generated/` are skipped as generated code. Only `lib/` is scanned — "
      "`test/`, `example/` and tooling are out of scope. `Colors.red`-style "
      "named palette references and `Color.fromARGB`/`fromRGBO` calls are not "
      "counted.")
    a("")
    a("## Per-kit counts")
    a("")
    a("Sorted **worst first** — the top of the table is the theming backlog.")
    a("")
    a("| package | tier | hardcoded | files scanned | files exempted |")
    a("| --- | --- | --- | --- | --- |")
    for r in ordered:
        if r["status"] == "FETCH_FAILED":
            a(f"| `{r['package']}` | {r['tier']} | — | — | — |")
            continue
        a(f"| `{r['package']}`{r['reason']} | {r['tier']} | "
          f"**{r['count']}** | {r['files_scanned']} | {r['files_skipped']} |")
    a("")
    if failures:
        failed = [r["package"] for r in ordered if r["status"] == "FETCH_FAILED"]
        a(f"Unscanned (fetch failed, retried next run): "
          + ", ".join(f"`{p}`" for p in failed) + ".")
        a("")

    # detail: file:line entries, worst kit first
    a("## Entries")
    a("")
    dirty = [r for r in ordered if r["count"]]
    if not dirty:
        a("No hardcoded colour literals found — every scanned kit is theme-ready.")
        a("")
    for r in dirty:
        a(f"### `{r['package']}` — {r['count']} literal"
          f"{'' if r['count'] == 1 else 's'}")
        a("")
        for e in r["entries"]:
            a(f"- `{e['path']}:{e['line']}` — `{e['literal']}` ({e['kind']})")
        a("")

    a("---")
    a("")
    a(f"Scanned {scanned} file{'' if scanned == 1 else 's'}, exempted {skipped}. "
      "Report-only: this tool always exits 0. Generated alongside "
      "[KIT_INDEX.md](KIT_INDEX.md) (API), [KIT_HEALTH.md](KIT_HEALTH.md) "
      "(hygiene) and [ADOPTION.md](ADOPTION.md) (app adoption).")
    a("")
    return "\n".join(out), {"total": total, "clean": len(clean),
                            "failures": failures, "scanned": scanned,
                            "skipped": skipped}


# ---------------------------------------------------------------------- main
def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description="Hardcoded-colour audit")
    ap.add_argument("--stdout", action="store_true", help="print, do not write")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 when docs/COLOR_AUDIT.md is out of date")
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
            current = AUDIT.read_text(encoding="utf-8") if AUDIT.is_file() else ""
            if current != text:
                print("docs/COLOR_AUDIT.md is stale — run: python3 tool/color_audit.py")
                return 1
            print("docs/COLOR_AUDIT.md up to date")
            return 0
        AUDIT.parent.mkdir(parents=True, exist_ok=True)
        AUDIT.write_text(text, encoding="utf-8", newline="\n")
    except OSError as exc:
        # report-only tool: never crash the run over a filesystem problem
        print(f"color_audit: cannot write {AUDIT}: {exc}", file=sys.stderr)
        return 0

    print(f"wrote {AUDIT.relative_to(ROOT)} — {stats['total']} hardcoded literal(s) · "
          f"{stats['clean']}/{len(kits)} clean · {stats['failures']} fetch failure(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
