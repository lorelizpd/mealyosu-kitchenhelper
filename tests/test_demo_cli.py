"""Public, zero-configuration acceptance test for mealyosu-kitchenhelper."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "examples" / "lunch-light.json"


class DemoCliTests(unittest.TestCase):
    def test_fixture_renders_a_local_card_without_credentials_or_network(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "meal-card.html"
            completed = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "mealyosu_kitchenhelper.demo",
                    "--fixture",
                    str(FIXTURE),
                    "--out",
                    str(output),
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertTrue(output.is_file())
            rendered = output.read_text(encoding="utf-8")
            self.assertIn("膳食推荐", rendered)
            self.assertIn("已确认 · 本轮有效", rendered)
            self.assertNotIn("本餐需核对", rendered)
            self.assertIn("MealYOSU", rendered)
            self.assertIn("--paper:#FDF8F0", rendered)
            self.assertIn("#C73E1D", rendered)
            self.assertNotIn("api_key", rendered.lower())

    def test_agent_confirmed_json_can_be_rendered_with_documented_input_flag(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "meal-card.html"
            completed = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "mealyosu_kitchenhelper.demo",
                    "--input",
                    str(FIXTURE),
                    "--out",
                    str(output),
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertTrue(output.is_file())
            self.assertIn("已确认 · 本轮有效", output.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
