#!/usr/bin/env python3
"""Root preflight for smart_kits_lab — runs on every `fast.py push`.

Two cheap layers, no Flutter SDK needed (~1 s):

  1. pubspec sanity — every pubspec.yaml has a `name:` and no tab characters.
  2. per-package Dart heuristic check — runs tool/dart_preflight.py with the
     package dir as cwd (so `package:` imports resolve against that package's
     own pubspec), covering smart_core/ and lab_app/ when they exist.

Exit 0 = clean, 1 = something reported (fast.py push treats 1 as fatal).
CI (`Flutter CI`) remains the single source of truth; this is the pre-push gate.
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DART_PREFLIGHT = ROOT / "tool" / "dart_preflight.py"
PACKAGES = ("smart_core", "lab_app")


def check_pubspecs() -> int:
    fails = 0
    for pub in sorted(ROOT.rglob("pubspec.yaml")):
        if any(p in {".dart_tool", "build"} for p in pub.parts):
            continue
        text = pub.read_text(errors="replace")
        rel = pub.relative_to(ROOT)
        if "\t" in text:
            print(f"{rel}: tab character in pubspec (use spaces)")
            fails += 1
        if not re.search(r"^name:\s*\S", text, re.M):
            print(f"{rel}: missing top-level `name:`")
            fails += 1
    return fails


def check_packages() -> int:
    fails = 0
    for pkg in PACKAGES:
        pkg_dir = ROOT / pkg
        if not (pkg_dir / "lib").is_dir():
            continue  # not created yet — nothing to check
        proc = subprocess.run(
            [sys.executable, str(DART_PREFLIGHT), "lib", "test"],
            cwd=str(pkg_dir),
        )
        if proc.returncode != 0:
            print(f"dart_preflight failed in {pkg}/")
            fails += 1
    return fails


def main() -> int:
    fails = check_pubspecs() + check_packages()
    print(f"preflight: {'FAIL' if fails else 'OK'} ({fails} package-level issue(s))")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
