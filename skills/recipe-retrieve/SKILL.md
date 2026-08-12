---
name: mealyosu-recipe-retrieve
description: Find positive recipe candidates from an enabled, licensed source before MealYOSU composes a meal.
---

# Recipe retrieval with provenance

Use this optional Skill when the user's Agent has a recipe-search tool, web access, or a local user-synced recipe source. It gives the Agent practical cooking methods, ingredient quantities, timing and substitution ideas; it does not replace MealYOSU's menu composition.

## Retrieval order

1. Collect the meal conditions: people, time, equipment, food culture, ingredients, and confirmed **hard exclusions**.
2. Select an enabled source from `sources/recipe-sources.yaml`. Never silently use `link_only` or `unknown` sources as a bundled corpus.
3. Apply direct exclusion terms before retrieval. Expand an explicitly declared culinary variant only when its relationship is ordinary and unambiguous (for example `sesame`/`芝麻` also filters `sesame oil`/`香油`); otherwise ask the user whether the variant is included. For a local Markdown source, use:

   ```bash
   python3 -m mealyosu_kitchenhelper.recipe_search \
     --source-root /path/to/user-synced-source \
     --query "ingredient cuisine" --exclude "term" --limit 3
   ```

4. Read the selected candidate's complete ingredient list and stated serving/quantity notes. A text filter is not an ingredient review and never an allergen safety guarantee.
5. Give the user no more than three useful candidates. If none survive, explain that no source candidate was selected and compose from ordinary cooking knowledge only, labelling it as an original draft.

## Response discipline

Keep two labels separate in the natural-language reply:

- **Source facts** — must name the title and source and include its link or exact local path, then state the source-provided ingredient quantities, method, timing, and serving information. Do not substitute a vague “local recipe source” label for the path.
- **MealYOSU reasoning** — how a candidate is adapted to this household's confirmed context; what becomes the staple/protein/plant component; what is deliberately not used; and which substitution is optional.

Give a compact source note only when a source materially informed the method, quantity, or substitution. Do not manufacture a citation just to make a menu sound authoritative. Cite links, not long copied recipe text.

## Safety and confirmation

Hard exclusions are filters for direct candidate ingredients. Before proposing the final menu, remind the user to perform an ingredient review and, where relevant, check labels and cross-contact. Do not claim a candidate is safe, suitable for a condition, or free of an allergen.

The retrieved material can enrich conversation, but it must not enter the final card unless the user confirms the final ordinary meal plan. The card contains neither raw source excerpts nor health/safety claims.
