#!/usr/bin/env python3
"""Public API index generator for smart_kits_lab.

For every kit in `tool/kit_pins.json` (tier then package order) this downloads
the repo tarball, parses every `lib/**/*.dart` inside it, and extracts the
**public top-level API**: classes, enums, mixins, typedefs, extensions,
top-level functions and top-level constants (anything `_`-prefixed is skipped).

Each symbol carries the first line of its nearest preceding `///` doc block,
when one is present.

Output: `docs/KIT_INDEX.md` — the one page that answers "which kit gives me
which class/function". Tier-2 kits are included and marked *app-level*.

Stdlib only (urllib + tarfile + re), no Flutter SDK, no git.

Determinism: kits are ordered by (tier, package), symbols alphabetically within
a kit, no timestamps, LF newlines. Back-to-back runs with unchanged inputs and
network results produce a byte-identical file.

Exit 0 on a completed run — a kit that cannot be fetched is recorded as
`FETCH_FAILED` and the run continues. Exit 1 only on a real bug (invalid pins
JSON, unwritable output).

Usage:
  python3 tool/kit_index.py               # fetch live, write docs/KIT_INDEX.md
  python3 tool/kit_index.py --stdout      # print, do not write
  python3 tool/kit_index.py --check       # exit 1 if docs/KIT_INDEX.md is stale
  python3 tool/kit_index.py --cache-dir D # cache tarballs in D (off by default)
  python3 tool/kit_index.py --offline     # only use cached tarballs, no network
  python3 tool/kit_index.py --timeout N   # per-request seconds (default 30)
"""
from __future__ import annotations

import argparse
import io
import json
import pathlib
import re
import sys
import tarfile
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PINS = ROOT / "tool" / "kit_pins.json"
INDEX = ROOT / "docs" / "KIT_INDEX.md"

TARBALL = "https://codeload.github.com/{repo}/tar.gz/refs/heads/{branch}"
FALLBACK_BRANCH = "master"   # admin_api_key_manager has no `main`; see README note

HEADER = (
    "<!-- GENERATED FILE — do not edit by hand. Regenerate with:\n"
    "     python3 tool/kit_index.py -->"
)

DOC_MAX = 120   # characters of one-line doc kept in the table


# ------------------------------------------------------------------- helpers
def load_pins() -> list:
    if not PINS.is_file():
        raise SystemExit("kit_index: tool/kit_pins.json missing")
    try:
        data = json.loads(PINS.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"kit_index: invalid tool/kit_pins.json — {exc}")
    kits = data.get("kits")
    if not isinstance(kits, list) or not kits:
        raise SystemExit("kit_index: tool/kit_pins.json has no `kits` list")
    for kit in kits:
        for field in ("package", "repo", "tier", "deps_class", "version"):
            if field not in kit:
                raise SystemExit(
                    f"kit_index: pin {kit.get('package', '?')} missing `{field}`"
                )
    return sorted(kits, key=lambda k: (k["tier"], k["package"]))


def fetch_tarball(repo: str, timeout: int, cache_dir: pathlib.Path | None,
                  offline: bool) -> tuple[bytes | None, str]:
    """(bytes, branch_used) or (None, reason). One retry per URL."""
    repo = repo if "/" in repo else f"Keshab1997/{repo}"
    name = repo.split("/")[-1]
    cache_file = cache_dir / f"{name}.tar.gz" if cache_dir else None
    if cache_file is not None and cache_file.is_file():
        return cache_file.read_bytes(), "cache"
    if offline:
        return None, "not cached"

    for branch in ("main", FALLBACK_BRANCH):
        url = TARBALL.format(repo=repo, branch=branch)
        for _attempt in range(2):                       # initial + 1 retry
            req = urllib.request.Request(
                url, headers={"User-Agent": "smart_kits_lab-kit-indexer"}
            )
            try:
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    blob = resp.read()
                if cache_file is not None:
                    cache_dir.mkdir(parents=True, exist_ok=True)
                    cache_file.write_bytes(blob)
                return blob, branch
            except urllib.error.HTTPError as exc:
                if exc.code == 404:
                    break                              # try the next branch
                last = f"HTTP {exc.code}"
            except Exception as exc:
                last = type(exc).__name__
        else:
            continue
    return None, locals().get("last", "unreachable")


# ------------------------------------------------------------------- parsing
KEYWORDS = {
    "if", "else", "for", "while", "do", "switch", "case", "default", "return",
    "break", "continue", "try", "catch", "finally", "throw", "rethrow", "assert",
    "await", "yield", "new", "const", "final", "var", "late", "static", "get",
    "set", "operator", "external", "factory", "super", "this", "import",
    "export", "part", "library", "typedef", "class", "enum", "mixin",
    "extension", "abstract", "sealed", "base", "interface", "covariant",
    "required", "async", "sync", "on", "in", "is", "as", "with", "extends",
    "implements", "show", "hide", "deferred",
}

DECL = re.compile(
    r"^(?P<mods>(?:(?:abstract|sealed|base|final|interface|mixin)\s+)*)"
    r"(?P<kw>class|enum|mixin|typedef|extension)\s+"
    r"(?P<rest>.+)$"
)
EXT_NAME = re.compile(r"^(?P<name>[A-Za-z_]\w*)")
TYPEDEF_NAME = re.compile(r"^(?P<name>[A-Za-z_]\w*)")
TYPEDEF_FN = re.compile(
    r"^(?:[\w<>,\[\]\?\.]+\s+)+(?P<name>[A-Za-z_]\w*)\s*(?:<[^>]*>)?\s*\("
)
FUNC = re.compile(
    r"^(?:external\s+)?(?P<ret>[A-Za-z_][\w<>,\[\]\?\.\s]*?)\s+"
    r"(?P<name>[A-Za-z_]\w*)\s*(?:<[^>]*>)?\s*\("
)
GETTER = re.compile(r"^(?:[\w<>,\[\]\?\.]+\s+)?get\s+(?P<name>[A-Za-z_]\w*)")
CONST = re.compile(
    r"^(?P<mods>(?:const|final|late|var)\s+)?"
    r"(?P<type>[A-Za-z_][\w<>,\[\]\?\.\s]*?)?\s*(?P<name>[A-Za-z_]\w*)\s*(?P<eq>=)"
)


def doc_for(lines: list, idx: int) -> str:
    """First line of the contiguous `///` block immediately above `lines[idx]`."""
    block: list[str] = []
    i = idx - 1
    while i >= 0:
        raw = lines[i].strip()
        if raw.startswith("///"):
            block.append(raw[3:].strip())
        elif raw.startswith("@") or raw == "":
            if raw == "" and block:
                break
            if raw == "" and not block:
                break
            # annotations sit between the doc block and the declaration
        else:
            break
        i -= 1
    if not block:
        return ""
    block.reverse()
    for line in block:                    # skip `///` separators and @param tags
        if line and not line.startswith("@") and not line.startswith("-"):
            return line
    return ""


def shorten(text: str) -> str:
    text = re.sub(r"\s+", " ", text).replace("|", r"\|").strip()
    text = text.strip("`").strip()
    if len(text) > DOC_MAX:
        cut = text[:DOC_MAX].rsplit(" ", 1)[0]
        text = (cut or text[:DOC_MAX]).rstrip(",;:") + "…"
    return text


def add(symbols: list, name: str, kind: str, doc: str) -> None:
    if not name or name.startswith("_") or name in KEYWORDS:
        return
    symbols.append({"name": name, "kind": kind, "doc": shorten(doc)})


def parse_dart(text: str, symbols: list) -> None:
    lines = text.splitlines()
    in_block_comment = False
    for i, line in enumerate(lines):
        stripped = line.strip()
        if in_block_comment:
            if "*/" in stripped:
                in_block_comment = False
            continue
        if stripped.startswith("/*"):
            if "*/" not in stripped:
                in_block_comment = True
            continue
        if not stripped or stripped.startswith("//"):
            continue
        if line[:1] in (" ", "\t"):        # top level only
            continue
        body = line.rstrip()

        m = DECL.match(body)
        if m:
            kw, rest = m.group("kw"), m.group("rest")
            if kw == "typedef":
                tm = TYPEDEF_FN.match(rest) or TYPEDEF_NAME.match(rest)
                if tm:
                    add(symbols, tm.group("name"), "typedef", doc_for(lines, i))
                continue
            if kw == "extension":
                em = EXT_NAME.match(rest)
                if em and em.group("name") != "on":
                    add(symbols, em.group("name"), "extension", doc_for(lines, i))
                continue
            # class / enum / mixin — name is the first identifier, skipping `const`-ctor noise
            name = re.match(r"^(?P<name>[A-Za-z_]\w*)", rest)
            if name:
                add(symbols, name.group("name"), kw, doc_for(lines, i))
            continue

        if body.startswith(("import ", "export ", "part ", "library ",
                            "@", "#", "}", ")", "]")):
            continue

        g = GETTER.match(body)
        if g and "(" not in body.split("get", 1)[0]:
            add(symbols, g.group("name"), "getter", doc_for(lines, i))
            continue

        f = FUNC.match(body)
        if f:
            ret = f.group("ret").strip()
            first = ret.split()[0] if ret.split() else ""
            if first not in KEYWORDS and f.group("name") not in KEYWORDS:
                add(symbols, f.group("name"), "function", doc_for(lines, i))
                continue

        c = CONST.match(body)
        if c and "(" not in body[: c.start("eq")]:
            mods = (c.group("mods") or "").strip()
            typ = (c.group("type") or "").strip()
            name = c.group("name")
            if name in KEYWORDS:
                continue
            # `const X = ...` / `const List<X> x = ...` / `List<X> x = ...`
            kind = "constant" if mods in ("const", "final", "late") or typ else "variable"
            if mods in ("const", "final"):
                kind = "constant"
            add(symbols, name, kind, doc_for(lines, i))


def extract(blob: bytes) -> tuple[list, int]:
    """Parse every lib/**/*.dart in the tarball -> (symbols, files parsed)."""
    symbols: list = []
    files = 0
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tar:
        for member in tar.getmembers():
            if not member.isfile():
                continue
            parts = member.name.split("/", 1)
            if len(parts) != 2:
                continue
            path = parts[1]
            if not (path == "lib" or path.startswith("lib/")):
                continue
            if not path.endswith(".dart"):
                continue
            handle = tar.extractfile(member)
            if handle is None:
                continue
            try:
                text = handle.read().decode("utf-8", "replace")
            except Exception:
                continue
            files += 1
            parse_dart(text, symbols)

    seen: set[str] = set()
    unique = []
    for sym in sorted(symbols, key=lambda s: (s["name"].lower(), s["name"], s["kind"])):
        key = sym["name"]
        if key in seen:                 # first occurrence wins (alphabetical, stable)
            continue
        seen.add(key)
        unique.append(sym)
    return unique, files


# -------------------------------------------------------------------- report
def build(kits: list, offline: bool, timeout: int,
          cache_dir: pathlib.Path | None) -> tuple[str, dict]:
    entries = []
    failures = 0
    for kit in kits:
        blob, how = fetch_tarball(kit["repo"], timeout, cache_dir, offline)
        if blob is None:
            failures += 1
            entries.append({**kit, "status": "FETCH_FAILED", "reason": how,
                            "symbols": [], "files": 0})
            print(f"  FETCH_FAILED {kit['package']}: {how}", file=sys.stderr)
            continue
        symbols, files = extract(blob)
        note = "" if how in ("main", "cache") else f" (branch `{how}`)"
        entries.append({**kit, "status": "OK", "reason": note,
                        "symbols": symbols, "files": files})
        print(f"  ok   {kit['package']}: {len(symbols)} symbols / {files} files",
              file=sys.stderr)

    total_symbols = sum(len(e["symbols"]) for e in entries)
    covered = sum(1 for e in entries if e["symbols"])

    out: list[str] = []
    a = out.append
    a(HEADER)
    a("")
    a("# KIT_INDEX — which kit gives me which class/function")
    a("")
    a(f"**{len(entries)} kits** · **{total_symbols} symbols** · "
      f"**{failures} fetch failures**")
    a("")
    a("Public top-level API per kit, generated from each repo's `lib/**/*.dart` "
      "(tarball of the default branch). Private (`_`) members, members inside "
      "classes, and `example/` code are excluded. Tier-1 kits are re-exported by "
      "`package:smart_core/smart_core.dart`; Tier-2 kits are **app-level** — "
      "depend on them directly. Versions and dependency classes come from "
      "`tool/kit_pins.json`; see [VERSION_CATALOG.md](../VERSION_CATALOG.md) for "
      "what each kit costs in dependencies and "
      "[MIGRATION.md](MIGRATION.md) for moving an app onto `smart_core`.")
    a("")
    a("Jump to: " + " · ".join(
        f"[`{e['package']}`](#{e['package'].replace('_', '-')})" for e in entries
    ))
    a("")

    for e in entries:
        scope = "app-level" if e["tier"] == 2 else "re-exported by `smart_core`"
        a(f"### {e['package']}")
        a("")
        a(f"tier **{e['tier']}** · deps_class **{e['deps_class']}** · "
          f"version **{e['version']}** · {scope} · "
          f"[`Keshab1997/{e['package']}`](https://github.com/{e['repo']}){e['reason']}")
        a("")
        if e["status"] == "FETCH_FAILED":
            a(f"_FETCH_FAILED_ — tarball unavailable ({e['reason']}). "
              "Symbols not indexed; the pin is still canonical in "
              "`tool/kit_pins.json`.")
            a("")
            continue
        if not e["symbols"]:
            a("_No public top-level declarations found in `lib/`._")
            a("")
            continue
        a("| symbol | kind | one-line doc |")
        a("| --- | --- | --- |")
        for sym in e["symbols"]:
            a(f"| `{sym['name']}` | {sym['kind']} | {sym['doc']} |")
        a("")

    a("---")
    a("")
    a(f"Generated by `tool/kit_index.py` — {covered}/{len(entries)} kits indexed "
      f"with at least one public symbol. Re-run after any kit release; the index "
      "is descriptive, never a substitute for the kit's own README.")
    a("")
    return "\n".join(out), {"total": total_symbols, "failures": failures,
                            "covered": covered}


# ---------------------------------------------------------------------- main
def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description="Generate docs/KIT_INDEX.md")
    ap.add_argument("--stdout", action="store_true", help="print, do not write")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 when docs/KIT_INDEX.md is out of date")
    ap.add_argument("--cache-dir", default=None,
                    help="cache tarballs here (default: no cache, writes nothing)")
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
            current = INDEX.read_text(encoding="utf-8") if INDEX.is_file() else ""
            if current != text:
                print("docs/KIT_INDEX.md is stale — run: python3 tool/kit_index.py")
                return 1
            print("docs/KIT_INDEX.md up to date")
            return 0
        INDEX.parent.mkdir(parents=True, exist_ok=True)
        INDEX.write_text(text, encoding="utf-8", newline="\n")
    except OSError as exc:
        print(f"kit_index: cannot write {INDEX}: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {INDEX.relative_to(ROOT)} — {len(kits)} kits · "
          f"{stats['total']} symbols · {stats['failures']} fetch failures · "
          f"{stats['covered']} kits with ≥1 symbol")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
