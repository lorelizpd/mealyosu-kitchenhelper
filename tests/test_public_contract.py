"""Safety contract for the public, no-storage Kitchen Helper DTO."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "examples" / "lunch-light.json"
SYSTEM_PROMPT = ROOT / "SYSTEM_PROMPT.md"
SKILL = ROOT / "SKILL.md"
INTERVIEW_SKILL = ROOT / "skills" / "preference-interview" / "SKILL.md"
MENU_SKILL = ROOT / "skills" / "menu-compose" / "SKILL.md"
SELECTIVE_EATING_SKILL = ROOT / "skills" / "selective-eating" / "SKILL.md"
QUICKSTART = ROOT / "QUICKSTART.md"
SCENARIOS = ROOT / "examples" / "menu-design-scenarios.md"
LICENSE = ROOT / "LICENSE"
PROMPT_BUNDLE = ROOT / "PROMPT-BUNDLE.md"
RECIPE_RETRIEVE_SKILL = ROOT / "skills" / "recipe-retrieve" / "SKILL.md"
RECIPE_SOURCES = ROOT / "sources" / "recipe-sources.yaml"
ENGLISH_README = ROOT / "README.en.md"
WORKFLOW_ART = ROOT / "assets" / "workflow.svg"
USAGE_GUIDE = ROOT / "USAGE.md"


class PublicContractTests(unittest.TestCase):
    def render(self, payload: dict) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as temporary_directory:
            fixture = Path(temporary_directory) / "input.json"
            output = Path(temporary_directory) / "output.html"
            fixture.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-m", "mealyosu_kitchenhelper.demo", "--fixture", str(fixture), "--out", str(output)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )

    def test_rejects_uncertain_or_health_fields_and_food_conclusions(self):
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        payload["checks_to_confirm"] = ["prepared_time_unknown"]
        completed = self.render(payload)
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("not allowed", completed.stderr)

    def test_rejects_card_generation_without_explicit_confirmation(self):
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        payload["confirmed_by_user"] = False
        completed = self.render(payload)
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("confirmation", completed.stderr)

    def test_rejects_sensitive_or_food_decision_text_in_suggestions(self):
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        payload["meal_suggestions"] = ["糖尿病所以建议别吃这道菜。"]
        completed = self.render(payload)
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("unsafe", completed.stderr)

    def test_rejects_english_health_or_food_safety_decisions(self):
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        payload["meal_suggestions"] = ["Safe for people with peanut allergy; you can eat this."]
        completed = self.render(payload)
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("unsafe", completed.stderr)

    def test_rejects_english_condition_specific_suitability_claims(self):
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        payload["meal_suggestions"] = ["This menu is suitable for diabetes."]
        completed = self.render(payload)
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("unsafe", completed.stderr)

    def test_rejects_french_allergy_suitability_claims(self):
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        payload["meal_suggestions"] = ["Ce menu convient aux personnes allergiques aux arachides et au sésame."]
        completed = self.render(payload)
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("unsafe", completed.stderr)

    def test_renders_a_french_card_without_a_medical_or_safety_claim(self):
        payload = {
            "schema_version": "kitchen_helper_v1",
            "confirmed_by_user": True,
            "locale": "fr",
            "meal_suggestions": ["Omelette aux légumes, pommes de terre rôties et salade."],
        }
        completed = self.render(payload)
        self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_renders_an_english_card_when_the_confirmed_payload_requests_it(self):
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        payload["locale"] = "en"
        payload["meal_suggestions"] = ["Warm chickpeas, roasted vegetables, and flatbread."]
        completed = self.render(payload)
        self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_rejects_card_generation_without_an_explicit_card_locale(self):
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        payload.pop("locale", None)
        completed = self.render(payload)
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("locale", completed.stderr)

    def test_open_system_prompt_connects_confirmation_skill_and_renderer(self):
        prompt = SYSTEM_PROMPT.read_text(encoding="utf-8")
        skill = SKILL.read_text(encoding="utf-8")
        for required in ("explicit confirmation", "confirmed_by_user", "kitchen_helper_v1", "SKILL.md"):
            self.assertIn(required, prompt)
        self.assertIn("explicitly confirmed", skill)

    def test_user_managed_preference_context_is_part_of_the_public_workflow(self):
        prompt = SYSTEM_PROMPT.read_text(encoding="utf-8")
        interview = INTERVIEW_SKILL.read_text(encoding="utf-8")
        for required in ("preference-interview", "The user owns", "memory", "candidate"):
            self.assertIn(required, prompt)
        for required in ("口味", "主食", "做法", "不保存", "健康"):
            self.assertIn(required, interview)

    def test_menu_skill_designs_a_balanced_meal_not_inventory_depletion(self):
        prompt = SYSTEM_PROMPT.read_text(encoding="utf-8")
        menu_skill = MENU_SKILL.read_text(encoding="utf-8")
        for required in ("menu-compose", "Dietary-health", "Chinese food aesthetics", "confirmation"):
            self.assertIn(required, prompt)
        for required in ("force every ingredient", "staple", "protein", "vegetable", "later meal", "cultural"):
            self.assertIn(required, menu_skill)

    def test_hard_exclusion_and_selective_eating_paths_are_explicit_and_non_medical(self):
        prompt = SYSTEM_PROMPT.read_text(encoding="utf-8")
        menu_skill = MENU_SKILL.read_text(encoding="utf-8")
        selective_skill = SELECTIVE_EATING_SKILL.read_text(encoding="utf-8")
        for required in ("hard exclusion", "cross-contact", "not a safety guarantee"):
            self.assertIn(required, prompt)
        for required in ("hard exclusions", "Do not claim the meal is safe", "cross-contact"):
            self.assertIn(required, menu_skill)
        for required in ("reliable accepted food", "separate", "do not hide", "growth"):
            self.assertIn(required, selective_skill)

    def test_quickstart_makes_the_skill_workflow_portable_without_a_profile_service(self):
        quickstart = QUICKSTART.read_text(encoding="utf-8")
        for required in ("SYSTEM_PROMPT.md", "preference-interview", "menu-compose", "kitchen_helper_v1", "--input"):
            self.assertIn(required, quickstart)
        for forbidden in ("SQLite", "MCP server", "API key"):
            self.assertNotIn(forbidden, quickstart)

    def test_single_field_agents_have_a_raw_json_prompt_bundle(self):
        bundle = PROMPT_BUNDLE.read_text(encoding="utf-8")
        for required in ("single system instruction", "Do not use Markdown fences", "kitchen_helper_v1", "medical diet"):
            self.assertIn(required, bundle)

    def test_examples_show_global_menu_design_and_the_license_is_publishable(self):
        scenarios = SCENARIOS.read_text(encoding="utf-8")
        license_text = LICENSE.read_text(encoding="utf-8")
        for required in ("Chinese family", "Mediterranean", "not inventory optimisation", "Conditional health"):
            self.assertIn(required, scenarios)
        self.assertIn("TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION", license_text)

    def test_readme_has_an_english_entrypoint_and_a_local_brand_aligned_workflow_visual(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        english = ENGLISH_README.read_text(encoding="utf-8")
        visual = WORKFLOW_ART.read_text(encoding="utf-8")
        for required in ("README.en.md", "assets/workflow.svg", "运行机制"):
            self.assertIn(required, readme)
        for required in ("portable, local-only", "How it works", "What is open, and what is not"):
            self.assertIn(required, english)
        for required in ("#FDF8F0", "#C73E1D", "User inputs / decisions", "Automatic local-Agent workflow"):
            self.assertIn(required, visual)
        for required in ("Gate 1", "Gate 2", "recipe-retrieve", "kitchen_helper_v1", "validate.py"):
            self.assertIn(required, readme)

    def test_usage_guide_covers_low_to_high_capability_agent_installation(self):
        usage = USAGE_GUIDE.read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        english = ENGLISH_README.read_text(encoding="utf-8")
        for required in ("Path A", "Path B", "Path C", "Path D", "PROMPT-BUNDLE.md", "native Skill support"):
            self.assertIn(required, usage)
        self.assertIn("USAGE.md", readme)
        self.assertIn("USAGE.md", english)

    def test_recipe_retrieval_is_positive_provenance_aware_and_exclusion_first(self):
        skill = RECIPE_RETRIEVE_SKILL.read_text(encoding="utf-8")
        sources = RECIPE_SOURCES.read_text(encoding="utf-8")
        for required in (
            "hard exclusions", "ingredient review", "serving", "Source facts", "MealYOSU reasoning",
            "exact local path", "sesame oil", "香油",
        ):
            self.assertIn(required, skill)
        for required in ("howtocook", "Unlicense", "user_sync", "link_only"):
            self.assertIn(required, sources)

    def test_system_routes_recipe_method_questions_to_the_provenance_aware_skill(self):
        prompt = SYSTEM_PROMPT.read_text(encoding="utf-8")
        menu_skill = MENU_SKILL.read_text(encoding="utf-8")
        for required in ("recipe-retrieve", "source facts", "MealYOSU reasoning"):
            self.assertIn(required, prompt)
        self.assertIn("recipe-retrieve", menu_skill)


if __name__ == "__main__":
    unittest.main(verbosity=2)
