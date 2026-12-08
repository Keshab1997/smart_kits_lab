#!/usr/bin/env python3
"""Migration codemod — move a local Flutter app checkout onto `smart_core`.

One command does the three mechanical parts of
[docs/MIGRATION.md](../docs/MIGRATION.md) for ANY app checkout:

  1. pubspec.yaml — remove every **Tier-1 kit** `git:` dependency and ensure
     exactly one `smart_core` entry pointing at the umbrella in this repo.
  2. imports — rewrite `package:<tier1kit>/<tier1kit>.dart` to
     `package:smart_core/smart_core.dart` across `lib/**` and `test/**`,
     collapsing several Tier-1 imports in one file into a single import and
     merging their `show`/`hide` clauses.
  3. reporting — sub-path imports of a Tier-1 kit (`package:x/src/...`,
     `package:x/other.dart`) are left alone and reported as WARN.

Never modified: `android/`, `ios/`, `.github/`, `AGENTS.md`, `pubspec.lock`,
`example/`, `build/`, `.dart_tool/`, or anything outside `--repo-dir`.

Tier classification comes from `tool/kit_pins.json`, resolved relative to this
script — so the codemod always agrees with the umbrella's pins.

Usage
-----
  python3 tool/migrate_app.py --repo-dir <path-to-app-checkout>
  python3 tool/migrate_app.py --repo-dir <path> --check   # dry run

Default mode applies in place and exits 0 (also when nothing needed changing).
`--check` changes nothing: exit 1 if changes are needed, 0 if already migrated.
Exit 2 when `--repo-dir` or its `pubspec.yaml` is missing.

Stdlib only. No network, no git, no Flutter SDK.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

SCRIPT = pathlib.Path(__file__).resolve()
ROOT = SCRIPT.parent.parent                      # repo root (tool/..)
PINS = ROOT / "tool" / "kit_pins.json"

SMART_CORE_PACKAGE = "smart_core"
SMART_CORE_IMPORT = "import 'package:smart_core/smart_core.dart';"
UMBRELLA_URL = "https://github.com/Keshab1997/smart_kits_lab.git"
UMBRELLA_PATH = "smart_core"

SCAN_ROOTS = ("lib", "test")
NEVER_TOUCH = {"android", "ios", ".github", "AGENTS.md", "pubspec.lock",
               "example", "build", ".dart_tool", ".git"}


# --------------------------------------------------------------------- pins
def load_tier1() -> set[str]:
    if not PINS.is_file():
        raise SystemExit(f"migrate_app: pins not found at {PINS}")
    try:
        data = json.loads(PINS.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"migrate_app: invalid tool/kit_pins.json — {exc}")
    kits = data.get("kits")
    if not isinstance(kits, list) or not kits:
        raise SystemExit("migrate_app: tool/kit_pins.json has no `kits` list")
    return {k["package"] for k in kits if k.get("tier") == 1 and "package" in k}


# ------------------------------------------------------------------ pubspec
def _indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def _entry_span(lines: list, start: int) -> int:
    """Index one past the last line of the mapping entry beginning at `start`."""
    base = _indent_of(lines[start])
    i = start + 1
    while i < len(lines):
        line = lines[i]
        if line.strip() and not line.lstrip().startswith("#"):
            if _indent_of(line) <= base:
                break
        i += 1
    return i


def _section_range(lines: list, section: str) -> tuple[int, int] | None:
    """(first, last+1) of a top-level `section:` block, or None."""
    for i, line in enumerate(lines):
        if re.match(rf"^{re.escape(section)}\s*:", line):
            end = len(lines)
            for j in range(i + 1, len(lines)):
                if lines[j].strip() and _indent_of(lines[j]) == 0:
                    end = j
                    break
            return i, end
    return None


def _smart_core_entry(indent: str, step: str) -> list:
    return [
        f"{indent}{SMART_CORE_PACKAGE}:",
        f"{indent}{step}git:",
        f"{indent}{step}{step}url: {UMBRELLA_URL}",
        f"{indent}{step}{step}path: {UMBRELLA_PATH}",
    ]


def _has_bad_smart_core(lines: list, first: int, last: int) -> bool:
    for i in range(first, last):
        if re.match(r"^(\s*)smart_core\s*:", lines[i]):
            end = _entry_span(lines, i)
            body = "\n".join(lines[i:end])
            return not ("smart_kits_lab" in body
                        and f"path: {UMBRELLA_PATH}" in body)
    return False


def migrate_pubspec(text: str, tier1: set[str]) -> tuple[str, dict]:
    lines = text.splitlines()
    removed: list[str] = []
    report = {"removed": removed, "added": False, "errors": []}

    span = _section_range(lines, "dependencies")
    if span is None:
        report["errors"].append("no `dependencies:` section in pubspec.yaml")
        return text, report
    sec_first, sec_last = span

    # detect the file's indentation step (2 spaces in every Flutter pubspec)
    step = "  "
    for i in range(sec_first + 1, sec_last):
        if lines[i].strip() and not lines[i].lstrip().startswith("#"):
            pad = lines[i][: _indent_of(lines[i])]
            if pad:
                step = pad
            break

    # pass 1 — remove tier-1 kit entries (repeat: spans shift as we delete)
    changed = True
    while changed:
        changed = False
        span = _section_range(lines, "dependencies")
        if span is None:
            break
        sec_first, sec_last = span
        for i in range(sec_first + 1, sec_last):
            m = re.match(r"^(\s+)([A-Za-z_][A-Za-z0-9_]*)\s*:", lines[i])
            if not m:
                continue
            name = m.group(2)
            if name not in tier1 or name == SMART_CORE_PACKAGE:
                continue
            end = _entry_span(lines, i)
            removed.append(name)
            del lines[i:end]
            changed = True
            break

    # pass 2 — exactly one canonical smart_core entry
    span = _section_range(lines, "dependencies")
    if span is None:
        report["errors"].append("`dependencies:` vanished during rewrite")
        return text, report
    sec_first, sec_last = span

    core_indices = [i for i in range(sec_first + 1, sec_last)
                    if re.match(r"^(\s*)smart_core\s*:", lines[i])]
    if len(core_indices) > 1:
        for i in reversed(core_indices[1:]):
            del lines[i: _entry_span(lines, i)]
        core_indices = core_indices[:1]

    if core_indices:
        i = core_indices[0]
        end = _entry_span(lines, i)
        if _has_bad_smart_core(lines, i, end):
            indent = lines[i][: _indent_of(lines[i])] or step
            lines[i:end] = _smart_core_entry(indent, step)
            report["added"] = True
    else:
        insert_at = sec_last
        while insert_at - 1 > sec_first and not lines[insert_at - 1].strip():
            insert_at -= 1      # keep trailing blank lines below the new entry
        lines[insert_at:insert_at] = _smart_core_entry(step, step)
        report["added"] = True

    out = "\n".join(lines)
    if text.endswith("\n"):
        out += "\n"
    return out, report


# ------------------------------------------------------------------- imports
IMPORT_RE = re.compile(
    r"^\s*import\s+(?P<q>['\"])(?P<uri>[^'\"]+)(?P=q)"
    r"(?P<clauses>(?:\s+(?:show|hide)\s+[^;]+?)*)\s*;\s*$"
)
MULTILINE_IMPORT = re.compile(
    r"import\s+(?P<q>['\"])(?P<uri>[^'\"]+)(?P=q)\s*(?P<clauses>[^;]*);", re.S
)


def _parse_clauses(clauses: str) -> tuple[set, set]:
    show: set[str] = set()
    hide: set[str] = set()
    for kind, names in re.findall(r"\b(show|hide)\s+([^;]+)", clauses):
        for name in re.split(r"[,\s]+", names.strip()):
            if name:
                (show if kind == "show" else hide).add(name)
    return show, hide


def _merge_clauses(hits: list) -> tuple[int, set, set]:
    """Decide the merged show/hide for the single smart_core import.

    Rules (order matters):

      * one import  -> keep its own clauses verbatim.
      * any import with no clauses -> the merged import must be bare: that
        import already pulled the kit's whole namespace, so a merged `show`
        would be wrong and a merged `hide` would silently apply to the entire
        umbrella (dropping symbols another kit needs).
      * every import claused -> union the `show`s and union the `hide`s.
    """
    parsed = [_parse_clauses(m.group("clauses") or "") for _s, _e, m in hits]
    if len(hits) == 1:
        return 1, parsed[0][0], parsed[0][1]
    if any(not show and not hide for show, hide in parsed):
        return 2, set(), set()
    show: set = set()
    hide: set = set()
    for s, h in parsed:
        show |= s
        hide |= h
    return 2, show, hide


def _fmt_clauses(count: int, show: set, hide: set) -> str:
    parts = []
    if show:
        parts.append("show " + ", ".join(sorted(show)))
    if hide:
        parts.append("hide " + ", ".join(sorted(hide)))
    return (" " + " ".join(parts)) if parts else ""


def rewrite_file(text: str, tier1: set[str], rel: str) -> tuple[str, list, list]:
    """Returns (new text, warnings, removed import uris)."""
    warnings: list[str] = []
    removed: list[str] = []

    def classify(uri: str):
        if not uri.startswith("package:"):
            return None
        rest = uri[len("package:"):]
        if "/" not in rest:
            return None
        pkg, path = rest.split("/", 1)
        if pkg not in tier1 or pkg == SMART_CORE_PACKAGE:
            return None
        if path == f"{pkg}.dart":
            return "entry"
        warnings.append(f"WARN {rel}: `{uri}` is a sub-path import of Tier-1 kit "
                        f"`{pkg}` — left untouched, review manually")
        return "subpath"

    hits = []
    for m in IMPORTS_ITER(text):
        if classify(m.group("uri")) == "entry":
            hits.append((m.start(), m.end(), m))
        elif m.group("uri").startswith(f"package:{SMART_CORE_PACKAGE}/") and \
                m.group("uri") != f"package:{SMART_CORE_PACKAGE}/smart_core.dart":
            warnings.append(f"WARN {rel}: `{m.group('uri')}` is not the umbrella "
                            "entrypoint — left untouched")

    if not hits:
        return text, warnings, removed

    hits.sort(key=lambda h: h[0])
    for _s, _e, m in hits:
        removed.append(m.group("uri"))

    first_start = hits[0][0]
    indent = re.match(r"[ \t]*", text[first_start:]).group(0)
    count, show, hide = _merge_clauses(hits)
    new_line = f"{indent}import 'package:smart_core/smart_core.dart'" \
               f"{_fmt_clauses(count, show, hide)};"

    # an existing bare smart_core import already covers everything: just drop
    for m in IMPORTS_ITER(text):
        if m.group("uri") == f"package:{SMART_CORE_PACKAGE}/smart_core.dart":
            s, h = _parse_clauses(m.group("clauses") or "")
            if not s and not h:
                new_line = ""

    pieces: list[str] = []
    prev = 0
    for idx, (s, e, _m) in enumerate(hits):
        pieces.append(text[prev:s])
        if idx == 0 and new_line:
            pieces.append(new_line)     # collapse everything into the first slot
            prev = e
            continue
        prev = e
        while prev < len(text) and text[prev] in " \t":
            prev += 1                    # swallow the orphaned indentation
        if prev < len(text) and text[prev] == "\n":
            prev += 1                    # and its newline
    pieces.append(text[prev:])
    return "".join(pieces), warnings, removed


def IMPORTS_ITER(text: str):
    """Statement-level `import ...;` matches (ignores mid-expression noise)."""
    for m in MULTILINE_IMPORT.finditer(text):
        line_start = text.rfind("\n", 0, m.start()) + 1
        if text[line_start: m.start()].strip():
            continue
        yield m


# ---------------------------------------------------------------------- main
def iter_dart_files(repo_dir: pathlib.Path) -> list:
    files: list[pathlib.Path] = []
    for root_name in SCAN_ROOTS:
        root = repo_dir / root_name
        if not root.is_dir():
            continue
        for path in sorted(root.rglob("*.dart")):
            rel_parts = path.relative_to(repo_dir).parts
            if any(part in NEVER_TOUCH for part in rel_parts):
                continue
            files.append(path)
    return files


def run(repo_dir: pathlib.Path, check: bool, tier1: set[str]) -> int:
    pubspec = repo_dir / "pubspec.yaml"
    if not pubspec.is_file():
        print(f"migrate_app: no pubspec.yaml in {repo_dir}", file=sys.stderr)
        return 2

    changes: list[str] = []
    warnings: list[str] = []
    removed_deps: list[str] = []
    added_core = False
    rewritten_imports = 0

    original = pubspec.read_text(encoding="utf-8")
    new_pubspec, report = migrate_pubspec(original, tier1)
    removed_deps = report["removed"]
    added_core = report["added"]
    for err in report["errors"]:
        warnings.append(f"WARN pubspec.yaml: {err}")
    if new_pubspec != original:
        changes.append("pubspec.yaml")
        if not check:
            pubspec.write_text(new_pubspec, encoding="utf-8", newline="")

    for path in iter_dart_files(repo_dir):
        rel = str(path.relative_to(repo_dir))
        original_dart = path.read_text(encoding="utf-8", errors="replace")
        new_dart, warns, removed = rewrite_file(original_dart, tier1, rel)
        warnings.extend(warns)
        if new_dart != original_dart:
            changes.append(rel)
            rewritten_imports += len(removed)
            if not check:
                path.write_text(new_dart, encoding="utf-8", newline="")

    if check:
        if changes:
            print(f"migrate_app: {len(changes)} file(s) need migration "
                  f"in {repo_dir}")
            for rel in changes:
                print(f"  would change  {rel}")
            for w in warnings:
                print(f"  {w}")
            return 1
        print(f"migrate_app: already migrated — no changes needed in {repo_dir}")
        for w in warnings:
            print(f"  {w}")
        return 0

    print(f"migrate_app: applied to {repo_dir}")
    print(f"  files changed       : {len(changes)}")
    print(f"  tier-1 deps removed : {len(removed_deps)}"
          + (f" ({', '.join(sorted(removed_deps))})" if removed_deps else ""))
    print(f"  smart_core added    : {'yes' if added_core else 'no (already present)'}")
    print(f"  kit imports rewritten: {rewritten_imports}")
    print(f"  warnings            : {len(warnings)}")
    for rel in changes:
        print(f"  changed  {rel}")
    for w in warnings:
        print(f"  {w}")
    if not changes:
        print("  (nothing to do — checkout was already migrated)")
    return 0


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Move a Flutter app checkout onto smart_core")
    ap.add_argument("--repo-dir", required=True, help="path to the app checkout")
    ap.add_argument("--check", action="store_true",
                    help="dry run: change nothing, exit 1 if work is needed")
    args = ap.parse_args(argv)

    repo_dir = pathlib.Path(args.repo_dir).expanduser()
    if not repo_dir.is_dir():
        print(f"migrate_app: --repo-dir not found: {repo_dir}", file=sys.stderr)
        return 2
    tier1 = load_tier1()
    return run(repo_dir.resolve(), args.check, tier1)


if __name__ == "__main__":
    raise SystemExit(main())
