#!/usr/bin/env python3
"""Tests for tool/migrate_app.py — stdlib unittest, fixture app trees.

Run from anywhere:

    python3 tool/tests/test_migrate_app.py

Every test copies a fixture into a tempfile directory first, so the fixtures in
tool/tests/fixtures/ are never mutated.
"""
from __future__ import annotations

import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
TOOL = HERE.parent
REPO = TOOL.parent
SCRIPT = TOOL / "migrate_app.py"
FIXTURES = HERE / "fixtures"

sys.path.insert(0, str(TOOL))
import migrate_app  # noqa: E402

TIER1 = migrate_app.load_tier1()


class FixtureCase(unittest.TestCase):
    """Each test gets a throwaway copy of a fixture tree."""

    fixture = "app_basic"

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="migrate_app_test_")
        self.addCleanup(self._tmp.cleanup)
        self.app = pathlib.Path(self._tmp.name) / self.fixture
        shutil.copytree(FIXTURES / self.fixture, self.app)
        self.snapshot = self._tree()

    # -- helpers ----------------------------------------------------------
    def _tree(self) -> dict:
        return {
            str(p.relative_to(self.app)): p.read_bytes()
            for p in sorted(self.app.rglob("*"))
            if p.is_file()
        }

    def run_cli(self, *extra: str):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--repo-dir", str(self.app), *extra],
            capture_output=True, text=True, timeout=60,
        )

    def apply(self):
        return self.run_cli()

    def check(self):
        return self.run_cli("--check")

    def read(self, rel: str) -> str:
        return (self.app / rel).read_text(encoding="utf-8")


# --------------------------------------------------------------------- tests
class TestPubspecFixture(FixtureCase):
    fixture = "app_basic"

    def test_fixture_has_expected_dependency_mix(self):
        text = self.read("pubspec.yaml")
        self.assertIn("app_pulse_kit:", text)          # tier-1
        self.assertIn("bangla_kit:", text)             # tier-1
        self.assertIn("smart_notify_kit:", text)       # tier-2
        self.assertIn("http: ^1.2.0", text)            # non-kit
        self.assertNotIn("smart_core:", text)

    def test_apply_removes_tier1_and_adds_one_smart_core(self):
        proc = self.apply()
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        text = self.read("pubspec.yaml")

        self.assertNotIn("app_pulse_kit", text)
        self.assertNotIn("bangla_kit", text)
        self.assertEqual(text.count("smart_core:"), 1)
        self.assertIn("url: https://github.com/Keshab1997/smart_kits_lab.git", text)
        self.assertIn("path: smart_core", text)

    def test_apply_never_touches_tier2_or_non_kit_deps(self):
        self.apply()
        text = self.read("pubspec.yaml")
        self.assertIn("smart_notify_kit:", text)
        self.assertIn("url: https://github.com/Keshab1997/smart_notify_kit.git", text)
        self.assertIn("http: ^1.2.0", text)
        self.assertIn("collection: ^1.18.0", text)
        self.assertIn("dev_dependencies:", text)
        self.assertIn("flutter_lints: ^4.0.0", text)

    def test_matches_surrounding_two_space_indentation(self):
        self.apply()
        lines = self.read("pubspec.yaml").splitlines()
        idx = lines.index("  smart_core:")
        self.assertEqual(lines[idx + 1], "    git:")
        self.assertEqual(lines[idx + 2],
                         "      url: https://github.com/Keshab1997/smart_kits_lab.git")
        self.assertEqual(lines[idx + 3], "      path: smart_core")

    def test_apply_is_idempotent(self):
        self.apply()
        once = self._tree()
        proc = self.apply()
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(once, self._tree(), "second apply changed files")
        self.assertIn("smart_core added    : no", proc.stdout)

    def test_check_on_unmigrated_tree_exits_1_and_changes_nothing(self):
        proc = self.check()
        self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
        self.assertEqual(self.snapshot, self._tree(), "--check modified files")

    def test_check_after_apply_exits_0(self):
        self.apply()
        self.assertEqual(self.check().returncode, 0)

    def test_existing_versioned_smart_core_is_rewritten_to_the_umbrella(self):
        pubspec = self.app / "pubspec.yaml"
        pubspec.write_text(
            self.read("pubspec.yaml").replace(
                "  http: ^1.2.0", "  smart_core: ^0.1.0\n  http: ^1.2.0"),
            encoding="utf-8")
        self.apply()
        text = self.read("pubspec.yaml")
        self.assertNotIn("smart_core: ^0.1.0", text)
        self.assertEqual(text.count("smart_core:"), 1)
        self.assertIn("path: smart_core", text)


class TestImportRewriteFixture(FixtureCase):
    fixture = "app_basic"

    def test_two_kit_imports_collapse_to_a_single_smart_core_import(self):
        self.apply()
        text = self.read("lib/main.dart")
        self.assertEqual(text.count("package:smart_core/smart_core.dart"), 1)
        self.assertNotIn("package:app_pulse_kit/", text)
        self.assertNotIn("package:bangla_kit/", text)
        # untouched neighbours survive, in place and in order
        self.assertIn("import 'package:flutter/material.dart';", text)
        self.assertIn("import 'package:http/http.dart' as http;", text)
        self.assertLess(text.index("smart_core"), text.index("http.dart"))

    def test_collapsed_import_leaves_no_blank_or_duplicate_lines(self):
        self.apply()
        lines = self.read("lib/main.dart").splitlines()
        self.assertEqual(lines.count("import 'package:smart_core/smart_core.dart';"), 1)
        self.assertNotIn("", lines[:3])
        self.assertEqual(len(lines), 5)

    def test_show_clause_survives_single_import_rewrite(self):
        text = migrate_app.rewrite_file(
            "import 'package:bangla_kit/bangla_kit.dart' show BanglaDigits, BanglaDate;\n",
            TIER1, "x.dart")[0]
        self.assertEqual(
            text,
            "import 'package:smart_core/smart_core.dart' show BanglaDate, BanglaDigits;\n")

    def test_merge_drops_clauses_when_any_import_is_unclaused(self):
        # a `hide BanglaDate` must NOT be applied to the whole umbrella
        self.apply()
        text = self.read("test/kit_test.dart")
        self.assertEqual(text.count("package:smart_core/smart_core.dart"), 1)
        self.assertNotIn("hide", text)
        self.assertNotIn("show", text)

    def test_merge_unions_show_clauses_when_all_are_claused(self):
        merged, _warns, _removed = migrate_app.rewrite_file(
            "import 'package:bangla_kit/bangla_kit.dart' show BanglaDigits;\n"
            "import 'package:app_pulse_kit/app_pulse_kit.dart' show AppPulse;\n",
            TIER1, "x.dart")
        self.assertEqual(
            merged,
            "import 'package:smart_core/smart_core.dart' show AppPulse, BanglaDigits;\n")

    def test_subpath_import_is_untouched_and_warned(self):
        proc = self.apply()
        text = self.read("lib/src/uses_subpath.dart")
        self.assertIn("import 'package:bangla_kit/src/bangla_digits.dart';", text)
        self.assertIn("package:smart_core/smart_core.dart", text)   # entrypoint still moves
        self.assertIn("package:smart_notify_kit/smart_notify_kit.dart", text)
        self.assertIn("WARN lib/src/uses_subpath.dart", proc.stdout)
        self.assertIn("sub-path import of Tier-1 kit `bangla_kit`", proc.stdout)

    def test_test_directory_imports_are_rewritten(self):
        self.apply()
        text = self.read("test/kit_test.dart")
        self.assertIn("import 'package:smart_core/smart_core.dart';", text)
        self.assertNotIn("package:bangla_kit/", text)
        self.assertNotIn("package:app_pulse_kit/", text)
        self.assertIn("import 'package:flutter_test/flutter_test.dart';", text)

    def test_file_without_kit_imports_is_not_rewritten(self):
        rel = "lib/untouched.dart"
        original = "import 'package:flutter/widgets.dart';\n\nconst int kX = 1;\n"
        (self.app / rel).write_text(original, encoding="utf-8")
        self.apply()
        self.assertEqual(self.read(rel), original)


class TestProtectedPaths(FixtureCase):
    fixture = "app_basic"

    PROTECTED = ("android/app/build.gradle", "ios/Runner/Info.plist",
                 ".github/workflows/ci.yml", "AGENTS.md", "pubspec.lock")

    def test_protected_files_are_byte_identical_after_apply(self):
        before = {rel: self.read(rel) for rel in self.PROTECTED}
        self.apply()
        for rel, content in before.items():
            self.assertEqual(self.read(rel), content, f"{rel} was modified")

    def test_nothing_outside_repo_dir_is_touched(self):
        sibling = self.app.parent / "sibling_app"
        sibling.mkdir()
        (sibling / "pubspec.yaml").write_text("name: sibling\n", encoding="utf-8")
        (sibling / "lib").mkdir()
        (sibling / "lib" / "main.dart").write_text(
            "import 'package:bangla_kit/bangla_kit.dart';\n", encoding="utf-8")
        before = (sibling / "pubspec.yaml").read_bytes(), \
                 (sibling / "lib" / "main.dart").read_bytes()
        self.apply()
        after = (sibling / "pubspec.yaml").read_bytes(), \
                (sibling / "lib" / "main.dart").read_bytes()
        self.assertEqual(before, after)

    def test_missing_repo_dir_exits_2(self):
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--repo-dir", str(self.app / "nope")],
            capture_output=True, text=True, timeout=60)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("--repo-dir not found", proc.stderr)

    def test_missing_pubspec_exits_2(self):
        (self.app / "pubspec.yaml").unlink()
        proc = self.apply()
        self.assertEqual(proc.returncode, 2)
        self.assertIn("no pubspec.yaml", proc.stderr)


class TestAlreadyMigratedFixture(FixtureCase):
    fixture = "app_migrated"

    def test_check_exits_0_and_makes_zero_edits(self):
        proc = self.check()
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("already migrated", proc.stdout)
        self.assertEqual(self.snapshot, self._tree(), "--check modified files")

    def test_apply_reports_no_changes(self):
        proc = self.apply()
        self.assertEqual(proc.returncode, 0)
        self.assertIn("files changed       : 0", proc.stdout)
        self.assertIn("smart_core added    : no", proc.stdout)
        self.assertEqual(self.snapshot, self._tree())

    def test_subpath_import_still_warns_but_is_not_rewritten(self):
        proc = self.check()
        self.assertIn("WARN lib/legacy_path.dart", proc.stdout)
        self.assertIn("package:bangla_kit/src/bangla_digits.dart",
                      self.read("lib/legacy_path.dart"))


class TestPinResolution(unittest.TestCase):
    def test_tier1_set_comes_from_kit_pins(self):
        self.assertIn("app_pulse_kit", TIER1)
        self.assertIn("bangla_kit", TIER1)
        self.assertIn("smart_voice_speech_kit", TIER1)
        self.assertNotIn("smart_notify_kit", TIER1)        # tier-2
        self.assertNotIn("admin_api_key_manager", TIER1)   # tier-2
        self.assertNotIn("http", TIER1)
        # Drift guard: TIER1 is exactly the tier-1 packages in the pins file, so
        # adding a kit never needs a magic number bumped here.
        pins = json.loads((TOOL / "kit_pins.json").read_text(encoding="utf-8"))
        expected = {k["package"] for k in pins["kits"] if k.get("tier") == 1}
        self.assertEqual(TIER1, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
