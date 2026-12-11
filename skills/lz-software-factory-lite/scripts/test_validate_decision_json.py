#!/usr/bin/env python3
"""Unit tests for validate_decision_json.py and static HTML assembly."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPTS_DIR.parent
EXAMPLE_JSON = SKILL_ROOT / "assets" / "decision-data.example.json"
TEMPLATE_HTML = SKILL_ROOT / "assets" / "decision-board-fui.html"
VALIDATOR_CLI = SCRIPTS_DIR / "validate_decision_json.py"

sys.path.insert(0, str(SCRIPTS_DIR))
import validate_decision_json as vdj  # noqa: E402


class TestValidateDecisionJson(unittest.TestCase):
    def setUp(self) -> None:
        self.base_payload = json.loads(EXAMPLE_JSON.read_text(encoding="utf-8"))

    def _write_json(self, tmpdir: str, name: str, payload: dict) -> Path:
        target = Path(tmpdir) / name
        target.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        return target

    def test_example_json_passes(self) -> None:
        res = vdj.validate_document(EXAMPLE_JSON)
        self.assertTrue(res["ok"], f"Expected valid example JSON, got errors: {res['errors']}")
        self.assertGreaterEqual(res["stats"]["steps"], 2)
        self.assertGreaterEqual(res["stats"]["items"], 2)

    def test_rejects_em_and_en_dash(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = copy.deepcopy(self.base_payload)
            bad["steps"][0]["subtitle"] = "Bad dash \u2014 should fail"
            p = self._write_json(tmpdir, "bad-dash.json", bad)
            res = vdj.validate_document(p)
            self.assertFalse(res["ok"])
            self.assertTrue(any("typography rule failed" in e for e in res["errors"]))

    def test_rejects_duplicate_item_ids(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = copy.deepcopy(self.base_payload)
            bad["steps"][0]["items"][1]["id"] = bad["steps"][0]["items"][0]["id"]
            p = self._write_json(tmpdir, "dup-id.json", bad)
            res = vdj.validate_document(p)
            self.assertFalse(res["ok"])
            self.assertTrue(any("duplicate item id" in e for e in res["errors"]))

    def test_rejects_missing_conditional_group_parent(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = copy.deepcopy(self.base_payload)
            first_parent_id = bad["steps"][0]["items"][0]["id"]
            del bad["steps"][1]["itemGroups"][first_parent_id]
            p = self._write_json(tmpdir, "missing-group.json", bad)
            res = vdj.validate_document(p)
            self.assertFalse(res["ok"])
            self.assertTrue(any("missing groups for parent items" in e for e in res["errors"]))

    def test_rejects_multiple_defaults_in_single_mode(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = copy.deepcopy(self.base_payload)
            for item in bad["steps"][0]["items"]:
                item["defaultSelected"] = True
            p = self._write_json(tmpdir, "multi-default.json", bad)
            res = vdj.validate_document(p)
            self.assertFalse(res["ok"])
            self.assertTrue(any("selectionMode='single'" in e for e in res["errors"]))

    def test_rejects_invalid_doc_url(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = copy.deepcopy(self.base_payload)
            bad["steps"][0]["items"][0]["docs"][0]["url"] = "javascript:alert(1)"
            p = self._write_json(tmpdir, "bad-url.json", bad)
            res = vdj.validate_document(p)
            self.assertFalse(res["ok"])
            self.assertTrue(any("http/https URL" in e for e in res["errors"]))

    def test_cli_out_escapes_script_tags_and_skips_write_on_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            # 1. Valid payload containing </script> in copy should escape cleanly
            ok_payload = copy.deepcopy(self.base_payload)
            ok_payload["steps"][0]["items"][0]["subtitle"] = "Safe handling for </script> tags."
            ok_json = self._write_json(tmpdir, "ok.json", ok_payload)
            ok_html = Path(tmpdir) / "index.html"

            proc = subprocess.run(
                [sys.executable, str(VALIDATOR_CLI), str(ok_json), "--template", str(TEMPLATE_HTML), "--out", str(ok_html)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
            self.assertTrue(ok_html.is_file())
            rendered = ok_html.read_text(encoding="utf-8")
            self.assertNotIn("Safe handling for </script>", rendered)
            self.assertIn(r"\u003c/script\u003e", rendered)

            # 2. Invalid payload with --out must NOT write HTML file
            bad_json = Path(tmpdir) / "bad.json"
            bad_json.write_text('{"schemaVersion": "0.0.0"}', encoding="utf-8")
            bad_html = Path(tmpdir) / "should-not-exist.html"
            proc_bad = subprocess.run(
                [sys.executable, str(VALIDATOR_CLI), str(bad_json), "--template", str(TEMPLATE_HTML), "--out", str(bad_html)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_bad.returncode, 1)
            self.assertFalse(bad_html.exists())


if __name__ == "__main__":
    unittest.main()
