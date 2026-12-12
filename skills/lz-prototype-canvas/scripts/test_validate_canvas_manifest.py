import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from validate_canvas_manifest import validate_manifest


class TestValidateCanvasManifest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.skill_dir = Path(__file__).resolve().parent.parent
        cls.example_path = cls.skill_dir / "assets" / "canvas-manifest.example.json"
        cls.script_path = Path(__file__).resolve().parent / "validate_canvas_manifest.py"
        cls.base_data = json.loads(cls.example_path.read_text(encoding="utf-8"))

    def _validate_obj(self, obj: dict) -> dict:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tmp:
            json.dump(obj, tmp, ensure_ascii=False)
            tmp_path = Path(tmp.name)
        try:
            return validate_manifest(tmp_path)
        finally:
            tmp_path.unlink(missing_ok=True)

    def test_example_manifest_passes(self) -> None:
        res = validate_manifest(self.example_path)
        self.assertTrue(res["valid"], f"Expected example manifest valid, got: {res}")
        self.assertEqual(res["summary"]["screens"], 4)
        self.assertEqual(res["summary"]["flowEdges"], 2)

    def test_rejects_spatial_overlap_on_same_page(self) -> None:
        bad = json.loads(json.dumps(self.base_data))
        bad["screens"][2]["bounds"]["x"] = 800  # overlaps D1 (0..1440) on p-desktop
        res = self._validate_obj(bad)
        self.assertFalse(res["valid"])
        self.assertTrue(any("Spatial overlap" in e for e in res["errors"]))

    def test_warns_tight_gutter_without_failing(self) -> None:
        tight = json.loads(json.dumps(self.base_data))
        tight["screens"][2]["bounds"]["x"] = 1460  # 20px apart (< gapPx=80), no overlap
        res = self._validate_obj(tight)
        self.assertTrue(res["valid"], f"Unexpected error: {res['errors']}")
        self.assertTrue(any("Tight spacing" in w for w in res["warnings"]))

    def test_rejects_missing_mobile_or_non_happy_states(self) -> None:
        no_mobile = json.loads(json.dumps(self.base_data))
        no_mobile["screens"] = [s for s in no_mobile["screens"] if s["kind"] != "mobile-screen"]
        res_m = self._validate_obj(no_mobile)
        self.assertFalse(res_m["valid"])
        self.assertTrue(any("mobile-screen" in e for e in res_m["errors"]))

        no_err = json.loads(json.dumps(self.base_data))
        for s in no_err["screens"]:
            s["states"] = [st for st in s["states"] if st != "error"] or ["default"]
        res_e = self._validate_obj(no_err)
        self.assertFalse(res_e["valid"])
        self.assertTrue(any("error" in e for e in res_e["errors"]))

    def test_rejects_mobile_touch_and_font_floor_violations(self) -> None:
        bad = json.loads(json.dumps(self.base_data))
        bad["screens"][3]["a11y"]["minTouchTargetPx"] = 32
        bad["screens"][3]["a11y"]["mobileInputFontPx"] = 13
        res = self._validate_obj(bad)
        self.assertFalse(res["valid"])
        self.assertTrue(any("minTouchTargetPx" in e for e in res["errors"]))
        self.assertTrue(any("mobileInputFontPx" in e for e in res["errors"]))

    def test_rejects_broken_flow_targets_and_dashes(self) -> None:
        bad = json.loads(json.dumps(self.base_data))
        bad["flows"][0]["steps"][0]["toScreenId"] = "NON_EXISTENT"
        bad["project"]["name"] = "Bad \u2014 Dash"
        res = self._validate_obj(bad)
        self.assertFalse(res["valid"])
        self.assertTrue(any("NON_EXISTENT" in e for e in res["errors"]))
        self.assertTrue(any("dash" in e.lower() for e in res["errors"]))

    def test_cli_out_emits_escaped_standalone_html(self) -> None:
        tricky = json.loads(json.dumps(self.base_data))
        tricky["project"]["name"] = "Alpha </script><script>alert(1)</script>"
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_dir = Path(tmpdir)
            json_path = tmp_dir / "manifest.json"
            out_path = tmp_dir / "canvas.html"
            json_path.write_text(json.dumps(tricky), encoding="utf-8")
            proc = subprocess.run(
                ["python3", str(self.script_path), str(json_path), "--out", str(out_path), "--json"],
                cwd="/tmp",
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            out_html = out_path.read_text(encoding="utf-8")
            self.assertIn("<\\/script><script>", out_html)
            self.assertIn("canvas-manifest", out_html)


if __name__ == "__main__":
    unittest.main()
