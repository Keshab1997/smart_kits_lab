#!/usr/bin/env python3
"""Tests for tool/adoption_report.py — stdlib unittest, no network.

Focus: the monorepo support that turned the last two `NO_PUBSPEC` verdicts into
real classifications. Every fetch result here is synthetic, so nothing touches
raw.githubusercontent.com.

Run from anywhere:

    python3 tool/tests/test_adoption_report.py
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
TOOL = HERE.parent
SCRIPT = TOOL / "adoption_report.py"

_spec = importlib.util.spec_from_file_location("adoption_report", SCRIPT)
ar = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ar)

KIT_ANALYTICS = (
    "dependencies:\n"
    "  smart_analytics_kit:\n"
    "    git:\n"
    "      url: https://github.com/Keshab1997/smart_analytics_kit\n"
    "      ref: main\n"
)
KIT_TIER2 = (
    "dependencies:\n"
    "  admin_api_key_manager:\n"
    "    git:\n"
    "      url: https://github.com/Keshab1997/admin_api_key_manager\n"
    "      ref: master\n"
)
NO_KITS = "dependencies:\n  flutter:\n    sdk: flutter\n  http: ^1.2.1\n"
UMBRELLA = (
    "dependencies:\n"
    "  smart_core:\n"
    "    git:\n"
    "      url: https://github.com/Keshab1997/smart_kits_lab.git\n"
    "      path: smart_core\n"
)


def _ok(path: str, body: str) -> dict:
    return {"path": path, "status": "ok", "body": body}


def _missing(path: str) -> dict:
    return {"path": path, "status": "404", "body": ""}


def _app(repo: str, *pubspecs: str) -> dict:
    return {"repo": repo, "branch": "main",
            "pubspecs": list(pubspecs) or [ar.DEFAULT_PUBSPEC]}


def _results(*fetches_lists) -> dict:
    out = {}
    for app, fetches in fetches_lists:
        ok = [f for f in fetches if f["status"] == "ok"]
        overall = "ok" if ok else (
            "error" if any(f["status"] == "error" for f in fetches) else "404")
        out[app] = {"status": overall, "fetches": fetches}
    return out


class TestInventory(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="adoption_inventory_")
        self.addCleanup(self._tmp.cleanup)
        self.dir = pathlib.Path(self._tmp.name)
        self._saved = ar.INVENTORY
        self.addCleanup(setattr, ar, "INVENTORY", self._saved)

    def _load(self, payload: dict) -> list:
        ar.INVENTORY = self.dir / "app_inventory.json"
        ar.INVENTORY.write_text(json.dumps(payload), encoding="utf-8")
        return ar.load_inventory()

    def test_default_pubspec_is_repo_root(self):
        apps = self._load({"apps": [{"repo": "plain"}]})
        self.assertEqual(apps[0]["pubspecs"], ["pubspec.yaml"])
        self.assertEqual(apps[0]["branch"], "main")

    def test_pubspecs_accepts_a_bare_string(self):
        apps = self._load({"apps": [{"repo": "mono",
                                     "pubspecs": "flutter_app/pubspec.yaml"}]})
        self.assertEqual(apps[0]["pubspecs"], ["flutter_app/pubspec.yaml"])

    def test_pubspecs_list_is_normalised(self):
        apps = self._load({"apps": [{
            "repo": "mono", "branch": "dev",
            "pubspecs": ["/apps/mobile/pubspec.yaml",
                         "apps/mobile/pubspec.yaml",      # duplicate collapses
                         "apps/admin/pubspec.yaml"],
        }]})
        self.assertEqual(apps[0]["pubspecs"],
                         ["apps/mobile/pubspec.yaml", "apps/admin/pubspec.yaml"])
        self.assertEqual(apps[0]["branch"], "dev")

    def test_escaping_paths_are_rejected(self):
        for bad in ("", "/", "../pubspec.yaml", "apps/../../etc/pubspec.yaml"):
            with self.assertRaises(SystemExit, msg=bad):
                self._load({"apps": [{"repo": "mono", "pubspecs": [bad]}]})

    def test_empty_pubspecs_is_rejected(self):
        with self.assertRaises(SystemExit):
            self._load({"apps": [{"repo": "mono", "pubspecs": []}]})


class TestCacheKeys(unittest.TestCase):
    def test_root_pubspec_keeps_the_legacy_key(self):
        self.assertEqual(ar.cache_stem("app", "main", "pubspec.yaml"),
                         "app@main")

    def test_nested_pubspec_gets_its_own_key(self):
        self.assertEqual(
            ar.cache_stem("keepit", "main", "flutter_app/pubspec.yaml"),
            "keepit@main__flutter_app_pubspec.yaml",
        )
        self.assertNotEqual(
            ar.cache_stem("keepit", "main", "flutter_app/pubspec.yaml"),
            ar.cache_stem("keepit", "main", "web_app/pubspec.yaml"),
        )

    def test_raw_url_points_at_the_nested_path(self):
        self.assertEqual(
            ar.RAW.format(repo="r", branch="b", path="apps/a/pubspec.yaml"),
            "https://raw.githubusercontent.com/Keshab1997/r/b/apps/a/pubspec.yaml",
        )


class TestMonorepoRows(unittest.TestCase):
    def setUp(self) -> None:
        self.pins = ar.load_pins()

    def _row(self, app: dict, fetches: list) -> dict:
        rows = ar.build_rows([app], self.pins, _results((app["repo"], fetches)))
        self.assertEqual(len(rows), 1)
        return rows[0]

    def test_nested_pubspec_is_no_longer_no_pubspec(self):
        app = _app("keepit", "flutter_app/pubspec.yaml")
        row = self._row(app, [_ok("flutter_app/pubspec.yaml", NO_KITS)])
        self.assertEqual(row["verdict"], ar.NO_KITS)
        self.assertEqual(row["scanned"], ["flutter_app/pubspec.yaml"])
        self.assertIn("flutter_app/pubspec.yaml", row["note"])

    def test_deps_from_every_pubspec_are_unioned(self):
        app = _app("mono", "apps/mobile/pubspec.yaml", "apps/admin/pubspec.yaml")
        row = self._row(app, [
            _ok("apps/mobile/pubspec.yaml", KIT_TIER2),
            _ok("apps/admin/pubspec.yaml", KIT_ANALYTICS),
        ])
        self.assertEqual(row["verdict"], ar.READY)          # tier-1 wins
        self.assertEqual({f["dep"] for f in row["found"].values()},
                         {"admin_api_key_manager", "smart_analytics_kit"})
        self.assertEqual(len(row["t1"]), 1)
        self.assertEqual(len(row["t2"]), 1)

    def test_one_missing_pubspec_does_not_sink_the_app(self):
        app = _app("mono", "apps/mobile/pubspec.yaml", "apps/admin/pubspec.yaml")
        row = self._row(app, [_missing("apps/mobile/pubspec.yaml"),
                              _ok("apps/admin/pubspec.yaml", KIT_TIER2)])
        self.assertEqual(row["verdict"], ar.TIER2_ONLY)
        self.assertEqual(row["scanned"], ["apps/admin/pubspec.yaml"])

    def test_every_path_missing_is_no_pubspec(self):
        app = _app("gone", "apps/a/pubspec.yaml", "apps/b/pubspec.yaml")
        row = self._row(app, [_missing("apps/a/pubspec.yaml"),
                              _missing("apps/b/pubspec.yaml")])
        self.assertEqual(row["verdict"], ar.NO_PUBSPEC)
        self.assertIn("apps/a/pubspec.yaml", row["note"])
        self.assertIn("apps/b/pubspec.yaml", row["note"])

    def test_umbrella_in_a_nested_pubspec_still_counts(self):
        app = _app("mono", "apps/mobile/pubspec.yaml")
        row = self._row(app, [_ok("apps/mobile/pubspec.yaml", UMBRELLA)])
        self.assertEqual(row["verdict"], ar.MIGRATED)
        self.assertEqual(row["umbrella"], "smart_core")


class TestReportRendering(unittest.TestCase):
    def setUp(self) -> None:
        self.pins = ar.load_pins()

    def test_monorepo_detail_lists_paths_and_pubspec_column(self):
        app = _app("mono", "apps/mobile/pubspec.yaml", "apps/admin/pubspec.yaml")
        rows = ar.build_rows([app], self.pins, _results((app["repo"], [
            _ok("apps/mobile/pubspec.yaml", KIT_TIER2),
            _ok("apps/admin/pubspec.yaml", KIT_ANALYTICS),
        ])))
        text = ar.build_report(rows, self.pins)
        self.assertIn("apps/mobile/pubspec.yaml`", text)
        self.assertIn("apps/admin/pubspec.yaml`", text)
        self.assertIn("| pubspec |", text)                  # monorepo column
        self.assertIn("Fetchable **1/1**", text)

    def test_single_pubspec_keeps_the_table_narrow(self):
        app = _app("plain")
        rows = ar.build_rows([app], self.pins,
                             _results((app["repo"], [_ok("pubspec.yaml", KIT_TIER2)])))
        text = ar.build_report(rows, self.pins)
        self.assertIn("| package | source | action | ref |", text)
        self.assertNotIn("| pubspec |", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
