#!/usr/bin/env python3
"""Deterministic VERSION_CATALOG.md generator for smart_kits_lab.

Sources (stdlib only, no Flutter SDK, no network by default):

  * tool/kit_pins.json          -- canonical kit registry (owner: Worker C)
  * smart_core/pubspec.yaml     -- optional; drives the `in_smart_core` column
  * lab_app/pubspec.yaml        -- optional; only used to report the lab app
                                   package name + whether it path-depends on the
                                   umbrella (informational footer)

Output is byte-identical for identical inputs: rows are sorted by tier then
package, no timestamps, no dict-iteration order, LF newlines, no trailing
whitespace.

Usage:
  python3 tool/gen_catalog.py            # offline, writes VERSION_CATALOG.md
  python3 tool/gen_catalog.py --check    # exit 1 if the file is stale
  python3 tool/gen_catalog.py --fetch    # refresh pin versions from raw.githubusercontent
  python3 tool/gen_catalog.py --stdout   # print instead of writing
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PINS = ROOT / "tool" / "kit_pins.json"
CATALOG = ROOT / "VERSION_CATALOG.md"
SMART_CORE = ROOT / "smart_core" / "pubspec.yaml"
LAB_APP = ROOT / "lab_app" / "pubspec.yaml"

RAW = "https://raw.githubusercontent.com/{repo}/main/pubspec.yaml"

PIN_FIELDS = ("package", "repo", "tier", "main_lib", "deps_class", "version")
DEPS_CLASSES = ("pure", "light", "platform")


# --------------------------------------------------------------------------- io
def load_pins(path: pathlib.Path = PINS) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_pins(data: dict, path: pathlib.Path = PINS) -> None:
    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


def sorted_kits(pins: dict) -> list:
    return sorted(pins["kits"], key=lambda k: (k["tier"], k["package"]))


# ------------------------------------------------------------- pubspec parsing
def _dep_block(text: str, section: str) -> list:
    """Names directly under `section:` (2-space indented keys)."""
    out, active = [], False
    for line in text.splitlines():
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*:", line):
            active = line.split(":", 1)[0].strip() == section
            continue
        if active:
            m = re.match(r"^  ([A-Za-z_][A-Za-z0-9_]*):", line)
            if m:
                out.append(m.group(1))
    return out


def read_pubspec(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    name = re.search(r"^name:\s*(\S+)", text, re.M)
    version = re.search(r"^version:\s*(\S+)", text, re.M)
    return {
        "text": text,
        "name": name.group(1) if name else None,
        "version": version.group(1) if version else None,
        "dependencies": _dep_block(text, "dependencies"),
        "dev_dependencies": _dep_block(text, "dev_dependencies"),
    }


def in_smart_core(pins: dict, core: dict | None) -> dict:
    """package -> "yes" / "no" / "-" (smart_core absent)."""
    if core is None:
        return {k["package"]: "-" for k in pins["kits"]}
    deps = set(core["dependencies"])
    return {k["package"]: ("yes" if k["package"] in deps else "no") for k in pins["kits"]}


# ------------------------------------------------------------------ the catalog
def render(pins: dict) -> str:
    core = read_pubspec(SMART_CORE) if SMART_CORE.is_file() else None
    lab = read_pubspec(LAB_APP) if LAB_APP.is_file() else None
    flags = in_smart_core(pins, core)
    kits = sorted_kits(pins)

    t1 = [k for k in kits if k["tier"] == 1]
    t2 = [k for k in kits if k["tier"] == 2]
    core_note = (
        f"`smart_core` {core['version'] or '?'} — {len(t1)} Tier-1 kits pinned"
        if core
        else "`smart_core/` not present in this tree yet — `in_smart_core` shown as `–`"
    )

    out: list[str] = []
    a = out.append
    a("# VERSION_CATALOG")
    a("")
    a("<!-- GENERATED FILE — do not edit by hand. Regenerate with:")
    a("     python3 tool/gen_catalog.py   (add --fetch to refresh pin versions) -->")
    a("")
    a(f"Canonical kit registry: **{len(kits)} kits** — {len(t1)} Tier-1 (go through "
      "`smart_core`), "
      f"{len(t2)} Tier-2 (always direct).")
    a("")
    a(f"Registry source: `tool/kit_pins.json`. Umbrella: {core_note}.")
    a("")
    a("`deps_class` — **pure**: nothing beyond `flutter` · "
      "**light**: only `shared_preferences`/`url_launcher`/`http`/`crypto`/" 
      "`package_info_plus`/`in_app_review`/`pdf`/`qr`/`image` · "
      "**platform**: anything else (Firebase, ads, notifications, ML Kit, …).")
    a("")
    a("## Tier-1 kits (re-exported by `smart_core`)")
    a("")
    a("| package | repo | tier | deps_class | version | in_smart_core |")
    a("| --- | --- | --- | --- | --- | --- |")
    for k in t1:
        a(f"| `{k['package']}` | `{k['repo']}` | {k['tier']} | {k['deps_class']} | "
          f"{k['version']} | {flags[k['package']]} |")
    a("")
    a("## Tier-2 kits (direct dependencies, never re-exported)")
    a("")
    a("| package | repo | tier | deps_class | version | in_smart_core |")
    a("| --- | --- | --- | --- | --- | --- |")
    for k in t2:
        a(f"| `{k['package']}` | `{k['repo']}` | {k['tier']} | {k['deps_class']} | "
          f"{k['version']} | {flags[k['package']]} |")
    a("")
    a("## Lab app")
    a("")
    if lab:
        path_dep = re.search(
            r"^\s+smart_core:\s*\n\s+path:\s*(\S+)", lab["text"], re.M
        )
        a(f"`lab_app` is package `{lab['name']}` ({lab['version'] or '?'}) and "
          + (
              f"depends on the umbrella by path (`{path_dep.group(1)}`)."
              if path_dep
              else "does **not** declare a `smart_core` path dependency yet."
          ))
    else:
        a("`lab_app/` not present in this tree yet — nothing to report.")
    a("")
    a("## Totals")
    a("")
    a(f"- kits: {len(kits)} ({len(t1)} Tier-1 + {len(t2)} Tier-2)")
    for cls in DEPS_CLASSES:
        n = sum(1 for k in kits if k["deps_class"] == cls)
        a(f"- deps_class `{cls}`: {n}")
    if core:
        reexported = sum(1 for k in t1 if flags[k["package"]] == "yes")
        a(f"- Tier-1 pinned into `smart_core`: {reexported}/{len(t1)}")
    a("")
    return "\n".join(out)


# ------------------------------------------------------------------- --fetch
def fetch_versions(pins: dict) -> int:
    """Refresh each pin's `version` from its repo's main-branch pubspec."""
    changed = 0
    for kit in pins["kits"]:
        url = RAW.format(repo=kit["repo"])
        try:
            with urllib.request.urlopen(url, timeout=20) as resp:
                text = resp.read().decode("utf-8", "replace")
        except Exception as exc:  # keep the pin, report, keep going
            print(f"  ! {kit['package']}: {exc}", file=sys.stderr)
            continue
        m = re.search(r"^version:\s*(\S+)", text, re.M)
        if m and m.group(1) != kit["version"]:
            print(f"  ~ {kit['package']}: {kit['version']} -> {m.group(1)}")
            kit["version"] = m.group(1)
            changed += 1
    return changed


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description="Generate VERSION_CATALOG.md")
    ap.add_argument("--fetch", action="store_true",
                    help="refresh pin versions from raw.githubusercontent.com")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 when VERSION_CATALOG.md is out of date")
    ap.add_argument("--stdout", action="store_true", help="print, do not write")
    args = ap.parse_args(argv)

    pins = load_pins()
    if args.fetch:
        print(f"fetching {len(pins['kits'])} kit pubspecs ...")
        changed = fetch_versions(pins)
        save_pins(pins)
        print(f"pins updated: {changed} version(s)")

    text = render(pins)

    if args.stdout:
        sys.stdout.write(text)
        return 0

    if args.check:
        current = CATALOG.read_text(encoding="utf-8") if CATALOG.is_file() else ""
        if current != text:
            print("VERSION_CATALOG.md is stale — run: python3 tool/gen_catalog.py")
            return 1
        print("VERSION_CATALOG.md up to date")
        return 0

    CATALOG.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {CATALOG.relative_to(ROOT)} ({len(pins['kits'])} kits)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
