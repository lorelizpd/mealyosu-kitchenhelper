# Run MealYOSU Kitchen Helper in your local Agent

This is a portable prompt-and-Skill package. It does not require a profile service, a cloud account, or a fixed Agent platform.

## 1. Give your Agent the Skill files

Use `SYSTEM_PROMPT.md` as the system instruction. Make these five files available to the same Agent:

```text
SKILL.md
skills/preference-interview/SKILL.md
skills/menu-compose/SKILL.md
skills/selective-eating/SKILL.md
skills/recipe-retrieve/SKILL.md
```

If your Agent supports a folder of Skills, copy the repository folder into that location. Otherwise, paste the system prompt and the five Skill documents into the Agent's local configuration. Do not change the confirmation requirement in `SKILL.md`.

For Agents that accept only one instruction field, use [PROMPT-BUNDLE.md](PROMPT-BUNDLE.md) instead. It is the same essential workflow in a single pasteable document; it does not pretend to be a platform-native installation.

## 2. Choose context yourself

The user may keep preferences only in the active conversation, in editable Markdown, or in the local memory mechanism offered by their Agent. When memory is enabled, the Agent must show a remembered or inferred preference back as a candidate and obtain a current confirmation before it affects a meal card.

## 3. Start a meal-design conversation

For example:

```text
Help me set up a meal context for two people. We have 35 minutes,
a stovetop and oven, tomatoes, chickpeas, eggs, spinach and bread.
We like bright flavours but do not want a very heavy dinner.
```

The Agent should ask only any missing high-value questions, then propose a coherent menu. It may save an ingredient for another meal when that creates a better table. Ask it to explain the balance of staple, protein, plant foods, colour/texture and cooking methods.

## 4. Confirm, then render an optional card

After the user explicitly confirms a plan, the Agent emits one `kitchen_helper_v1` JSON object. It must contain `locale: "en"`, `locale: "zh"`, or `locale: "fr"` to match the requested card language. Save that object locally, then render it without network access:

```bash
cd path/to/mealyosu-kitchenhelper
python3 -m mealyosu_kitchenhelper.demo \
  --input /tmp/confirmed-meal.json --out /tmp/kitchen-helper.html
```

Open `/tmp/kitchen-helper.html` in a browser. The renderer refuses an unconfirmed plan, unknown fields, raw sensitive facts, and individual food-safety conclusions.

## Optional: connect a local recipe source

The package contains no recipe corpus. For a permitted local source such as a user-synced copy of HowToCook, search it without network access before asking the Agent to adapt a recipe:

```bash
python3 -m mealyosu_kitchenhelper.recipe_search \
  --source-root /path/to/HowToCook \
  --query "tomato egg" --exclude "sesame" --limit 3
```

Give the candidates to `recipe-retrieve` / your Agent. The CLI only filters direct text matches; the Agent and user must still review original ingredients, quantities, labels and cross-contact where relevant. Registry and license status: [sources/recipe-sources.yaml](sources/recipe-sources.yaml).

## 5. Keep the boundary

This agent can offer general everyday meal-structure guidance. For allergy, medication, illness, swallowing, pregnancy, storage safety or other condition-dependent questions, it should pause the card flow and say what needs verification; it must not issue personal medical or food-safety decisions.
