"""Public CLI tests for the optional local recipe-source adapter."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from mealyosu_kitchenhelper.recipe_search import search


ROOT = Path(__file__).resolve().parents[1]


class RecipeSearchTests(unittest.TestCase):
    def test_searches_a_user_synced_recipe_source_and_filters_direct_exclusions(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            source_root = Path(temporary_directory)
            (source_root / "courgette-omelette.md").write_text(
                "# Courgette omelette\n\n## Ingredients\n- eggs: 4\n- courgette: 2\n- potato: 500g\n",
                encoding="utf-8",
            )
            (source_root / "sesame-omelette.md").write_text(
                "# Sesame omelette\n\n## Ingredients\n- eggs: 4\n- sesame: 1 tbsp\n",
                encoding="utf-8",
            )
            completed = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "mealyosu_kitchenhelper.recipe_search",
                    "--source-root",
                    str(source_root),
                    "--query",
                    "omelette",
                    "--exclude",
                    "sesame",
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            result = json.loads(completed.stdout)
            self.assertEqual([item["title"] for item in result["candidates"]], ["Courgette omelette"])
            self.assertTrue(result["ingredient_review_required"])

    def test_accepts_natural_multi_word_queries_without_shell_quoting(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            source_root = Path(temporary_directory)
            (source_root / "tomato-egg.md").write_text(
                "# Tomato egg\n\n## Ingredients\n- tomato\n- egg\n",
                encoding="utf-8",
            )
            completed = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "mealyosu_kitchenhelper.recipe_search",
                    "--source-root",
                    str(source_root),
                    "--query",
                    "tomato",
                    "egg",
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual(json.loads(completed.stdout)["candidates"][0]["title"], "Tomato egg")

    def test_expands_a_declared_sesame_exclusion_to_common_culinary_terms(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            source_root = Path(temporary_directory)
            (source_root / "with-sesame-oil.md").write_text(
                "# Noodles\n\n## Ingredients\n- noodle\n- 香油\n", encoding="utf-8"
            )
            (source_root / "plain-noodles.md").write_text(
                "# Plain noodles\n\n## Ingredients\n- noodle\n- salt\n", encoding="utf-8"
            )
            completed = subprocess.run(
                [sys.executable, "-m", "mealyosu_kitchenhelper.recipe_search", "--source-root", str(source_root),
                 "--query", "noodle", "--exclude", "sesame"],
                cwd=ROOT, capture_output=True, text=True, check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            result = json.loads(completed.stdout)
            self.assertEqual([item["title"] for item in result["candidates"]], ["Plain noodles"])
            self.assertIn("香油", result["direct_exclusions_applied"])

    def test_ranks_title_matches_above_incidental_text_matches_and_skips_templates(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            source_root = Path(temporary_directory)
            (source_root / "incidental.md").write_text(
                "# Rice cake\n\nSee tomato and egg notes elsewhere.\n", encoding="utf-8"
            )
            (source_root / "tomato-egg.md").write_text(
                "# Tomato egg soup\n\n## Ingredients\n- tomato\n- egg\n", encoding="utf-8"
            )
            template = source_root / "template"
            template.mkdir()
            (template / "tomato-egg.md").write_text("# Tomato egg template\n", encoding="utf-8")
            result = search(source_root, "tomato egg", [], 3)
            self.assertEqual([item["title"] for item in result["candidates"]], ["Tomato egg soup", "Rice cake"])
