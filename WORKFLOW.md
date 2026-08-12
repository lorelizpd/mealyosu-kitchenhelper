# Open workflow

This package is portable: give its system prompt and Skills to any local Agent. The user — not this repository — chooses whether preference context lives only in the conversation, in editable Markdown, or in that Agent's local memory.

```text
“Help establish a meal context for …”
        ↓
preference-interview: ask only useful, editable questions
        ↓
user confirms the context for this meal
        ↓
ingredients + people + time + tools + occasion
        ↓
optional recipe-retrieve: licensed local source → direct-exclusion filter → ingredient review
        ↓
menu-compose: build 1–3 balanced menu options and explain the composition
        ↓
user confirms one option
        ↓
root SKILL.md emits kitchen_helper_v1 JSON
        ↓
validate.py rejects unknown, unconfirmed, sensitive, or unsafe content
        ↓
render.py creates a local HTML meal memo
```

The agent must not optimize only for inventory depletion or stated favourites. It considers a practical meal structure, colour/texture/cooking-method contrast, cultural fit, and the user's actual constraints. It may suggest keeping some ingredients for another meal.

When a recipe source materially informs a method, quantity, serving adjustment, or substitution, the natural-language reply separates **Source facts** from **MealYOSU reasoning**. The source is a practical cooking input; the MealYOSU layer decides whether it belongs in this meal. Direct text filters are not complete ingredient reviews or safety guarantees.

If health or food-safety uncertainty appears, pause the card path and give only a short “needs verification” explanation. Do not save the health fact through this package and do not make an individual food decision.
