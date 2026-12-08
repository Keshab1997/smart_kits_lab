#!/usr/bin/env python3
"""Compatibility gate for smart_kits_lab. Exit 0 = consistent, 1 = drift.

Four checks, all stdlib, no Flutter SDK, offline:

  (a) schema      — tool/kit_pins.json is valid, complete and canonical:
                    every field present, tiers 1|2 (28 + 6 = 34 kits), no
                    duplicate packages, repo = Keshab1997/<package>,
                    main_lib = lib/<package>.dart, deps_class is pure|light|
                    platform, versions look like semver, tier-2 all "platform",
                    and the list is sorted by tier then package.
  (b) catalog     — VERSION_CATALOG.md is byte-identical to a fresh
                    `python3 tool/gen_catalog.py` render.
  (c) umbrella    — when smart_core/ exists: every kit git dependency declared in
                    smart_core/pubspec.yaml maps to a tier-1 pin (textual parse).
  (d) lab app     — when lab_app/ exists: it declares a `smart_core` path
                    dependency (`smart_core: { path: ... }`).

Missing smart_core/ or lab_app/ prints SKIPPED for that check and still exits 0.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tool"))

PINS = ROOT / "tool" / "kit_pins.json"
CATALOG = ROOT / "VERSION_CATALOG.md"
SMART_CORE = ROOT / "smart_core" / "pubspec.yaml"
LAB_APP = ROOT / "lab_app" / "pubspec.yaml"

PIN_FIELDS = ("package", "repo", "tier", "main_lib", "deps_class", "version")
DEPS_CLASSES = ("pure", "light", "platform")
TIER1_COUNT, TIER2_COUNT = 28, 6
TOTAL = TIER1_COUNT + TIER2_COUNT
SEMVER = re.compile(r"^\d+\.\d+\.\d+([-+][0-9A-Za-z.\-+]+)?$")

fails: list[str] = []


def fail(msg: str) -> None:
    fails.append(msg)


# --------------------------------------------------------------------- helpers
def parse_deps(text: str, section: str = "dependencies") -> dict:
    """Top-level `section:` entries with their raw indented body (textual parse)."""
    deps: dict[str, str] = {}
    active, current, body = False, None, []
    for line in text.splitlines():
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*:", line):
            if active and current:
                deps[current] = "\n".join(body)
            active = line.split(":", 1)[0].strip() == section
            current, body = None, []
            continue
        if not active:
            continue
        m = re.match(r"^  ([A-Za-z_][A-Za-z0-9_]*):(.*)$", line)
        if m:
            if current:
                deps[current] = "\n".join(body)
            current, body = m.group(1), [m.group(2)]
        elif current is not None:
            body.append(line)
    if active and current:
        deps[current] = "\n".join(body)
    return deps


# ------------------------------------------------------------------ (a) schema
def check_schema() -> dict | None:
    if not PINS.is_file():
        fail(f"(a) schema: {PINS.relative_to(ROOT)} missing")
        return None
    try:
        data = json.loads(PINS.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"(a) schema: invalid JSON — {exc}")
        return None

    if not isinstance(data, dict) or not isinstance(data.get("kits"), list):
        fail('(a) schema: top level must be {"kits": [...]}')
        return None

    kits = data["kits"]
    if len(kits) != TOTAL:
        fail(f"(a) schema: expected {TOTAL} kits, found {len(kits)}")

    seen: set[str] = set()
    for i, kit in enumerate(kits):
        tag = kit.get("package", f"#{i}") if isinstance(kit, dict) else f"#{i}"
        if not isinstance(kit, dict):
            fail(f"(a) schema: entry {i} is not an object")
            continue
        for field in PIN_FIELDS:
            if field not in kit:
                fail(f"(a) schema: {tag} missing field `{field}`")
        missing = [f for f in PIN_FIELDS if f not in kit]
        if missing:
            continue
        pkg = kit["package"]
        if pkg in seen:
            fail(f"(a) schema: duplicate package `{pkg}`")
        seen.add(pkg)

        if not re.match(r"^[a-z][a-z0-9_]*$", str(pkg)):
            fail(f"(a) schema: {pkg} is not a valid package name")
        if kit["repo"] != f"Keshab1997/{pkg}":
            fail(f"(a) schema: {pkg} repo must be Keshab1997/{pkg}, got {kit['repo']!r}")
        if kit["tier"] not in (1, 2) or not isinstance(kit["tier"], int):
            fail(f"(a) schema: {pkg} tier must be 1 or 2, got {kit['tier']!r}")
        if kit["tier"] == 2 and kit["deps_class"] != "platform":
            fail(f"(a) schema: {pkg} is tier-2 and must be deps_class `platform`")
        if kit["main_lib"] != f"lib/{pkg}.dart":
            fail(f"(a) schema: {pkg} main_lib must be lib/{pkg}.dart, "
                 f"got {kit['main_lib']!r}")
        if kit["deps_class"] not in DEPS_CLASSES:
            fail(f"(a) schema: {pkg} deps_class must be one of {DEPS_CLASSES}")
        if not SEMVER.match(str(kit["version"])):
            fail(f"(a) schema: {pkg} version {kit['version']!r} is not semver")

    t1 = sum(1 for k in kits if isinstance(k, dict) and k.get("tier") == 1)
    t2 = sum(1 for k in kits if isinstance(k, dict) and k.get("tier") == 2)
    if (t1, t2) != (TIER1_COUNT, TIER2_COUNT):
        fail(f"(a) schema: tier split must be {TIER1_COUNT}/{TIER2_COUNT}, got {t1}/{t2}")

    key = [(k["tier"], k["package"]) for k in kits
           if isinstance(k, dict) and "tier" in k and "package" in k]
    if key != sorted(key):
        fail("(a) schema: kits must be sorted by tier then package")
    return data


# ----------------------------------------------------------------- (b) catalog
def check_catalog() -> None:
    if not CATALOG.is_file():
        fail("(b) catalog: VERSION_CATALOG.md missing — run python3 tool/gen_catalog.py")
        return
    try:
        import gen_catalog
    except Exception as exc:
        fail(f"(b) catalog: cannot import tool/gen_catalog.py — {exc}")
        return
    fresh = gen_catalog.render(gen_catalog.load_pins())
    current = CATALOG.read_text(encoding="utf-8")
    if fresh != current:
        diff = [
            f"    first difference at line {i}"
            for i, (a, b) in enumerate(
                zip(current.splitlines(), fresh.splitlines()), start=1
            )
            if a != b
        ][:1]
        fail("(b) catalog: VERSION_CATALOG.md is stale — "
             "run python3 tool/gen_catalog.py" + (f"\n{diff[0]}" if diff else ""))


# ----------------------------------------------------------------- (c) umbrella
def check_umbrella(pins: dict) -> None:
    if not SMART_CORE.is_file():
        print("SKIPPED (c) umbrella: smart_core/ not present")
        return
    text = SMART_CORE.read_text(encoding="utf-8", errors="replace")
    deps = parse_deps(text, "dependencies")
    tier1 = {k["package"]: k for k in pins["kits"] if k["tier"] == 1}
    kits_seen = 0
    for name, body in deps.items():
        if not re.search(r"^\s+(git|path|url):", body, re.M):
            continue  # pub.dev / sdk dep — not a kit pin
        if re.search(r"^\s+path:\s*\.\.?/", body, re.M):
            continue  # local sibling, not a kit
        kits_seen += 1
        if name not in tier1:
            kind = "tier-2" if any(k["package"] == name for k in pins["kits"]) else "unknown"
            fail(f"(c) umbrella: smart_core depends on `{name}` ({kind}) — "
                 "only tier-1 kits may be pulled in by the umbrella")
    print(f"OK (c) umbrella: {kits_seen} kit dep(s) in smart_core/pubspec.yaml, "
          f"all tier-1" if not fails else
          f"FAIL (c) umbrella: {kits_seen} kit dep(s) inspected")


# ------------------------------------------------------------------ (d) lab app
def check_lab_app() -> None:
    if not LAB_APP.is_file():
        print("SKIPPED (d) lab_app: lab_app/ not present")
        return
    text = LAB_APP.read_text(encoding="utf-8", errors="replace")
    deps = parse_deps(text, "dependencies")
    body = deps.get("smart_core", "")
    if not body:
        fail("(d) lab_app: no `smart_core` dependency in lab_app/pubspec.yaml")
        return
    if not re.search(r"^\s+path:\s*\S+", body, re.M):
        fail("(d) lab_app: `smart_core` must be a path dependency "
             "(smart_core: { path: ../smart_core })")
        return
    print("OK (d) lab_app: depends on smart_core by path")


def main() -> int:
    data = check_schema()
    if data:
        check_catalog()
        check_umbrella(data)
        check_lab_app()
    else:
        print("SKIPPED (b)(c)(d): pins unreadable")

    if fails:
        print("compat_check: FAIL")
        for msg in fails:
            print(f"  - {msg}")
        return 1
    print("compat_check: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
