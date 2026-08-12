# MealYOSU Kitchen Helper

<p align="center"><img src="docs/social-preview.png" alt="MealYOSU Kitchen Helper · 食有数 · 厨房小助手" width="640"></p>

[English](README.en.md) · [中文](README.md)

A portable, local-only Skill and workflow example for an everyday dietary-health meal-design Agent. It turns a user's **explicitly confirmed** everyday preferences, ingredients, time, equipment and occasion into a considered meal proposal and, only after a second confirmation, a local meal memo card.

This is not the hosted MealYOSU product. It does not connect to a website, external API, MCP server, database or any hosted service. It does not diagnose, retain user data, or decide that someone can or cannot eat a food.

## Choose your setup

- **A chatbot with one custom-instruction field**: copy [PROMPT-BUNDLE.md](PROMPT-BUNDLE.md) and follow [USAGE.md](USAGE.md) Path A. No code is required for the conversation.
- **A local Agent with multiple Skills**: install `SYSTEM_PROMPT.md` and the Skill files, following [USAGE.md](USAGE.md) Path B.
- **A Python 3.10+ environment too**: follow Path C to render a deterministic local HTML meal memo.
- **A permitted local recipe source**: follow Path D to add source-aware methods, quantities and timings.

See the complete step-by-step guide in [USAGE.md](USAGE.md).

## How it works

![MealYOSU Kitchen Helper local workflow](assets/workflow.svg)

This is an **executable architecture**, not a conceptual diagram: green gates are required user confirmations; all other nodes are automatically run by the local Agent after these Prompt/Skills are installed. An optional recipe-retrieval Skill may look through a user-synchronised, permitted local source. It keeps source facts separate from MealYOSU's menu reasoning. Only an ordinary meal plan explicitly confirmed for this meal can become JSON and a local HTML card.

```mermaid
flowchart LR
  subgraph U[User: the only input and confirmation actor]
    U0[Input: people, time, equipment, occasion<br/>optional: ingredients, culture, goal]
    G1{Gate 1: confirm or edit<br/>this meal context}
    G2{Gate 2: select and explicitly confirm<br/>one menu}
    U1[Save JSON; run the local render command]
  end
  subgraph A[User's local Agent: automatic execution]
    I[preference-interview<br/>asks only missing menu-changing questions]
    R{Method, quantity, substitution<br/>or source provenance requested?}
    S[recipe-retrieve, optional<br/>searches a permitted user-synced source;<br/>filters confirmed direct exclusions first]
    M[menu-compose<br/>creates 1–3 candidates; separates<br/>Source facts / MealYOSU reasoning]
    J[root SKILL.md<br/>emits raw kitchen_helper_v1 JSON]
    V[validate.py<br/>rejects unconfirmed, sensitive or unsafe DTOs]
    H[render.py<br/>deterministically creates local HTML Meal Memo]
  end
  U0 --> I --> G1
  G1 --> R
  R -- yes --> S --> M
  R -- no --> M
  M --> G2 --> J --> U1 --> V --> H
```

The Agent must not use interview inferences as constraints before Gate 1, and it must not emit JSON or a card before Gate 2. `recipe-retrieve` runs only when the user wants a method, quantity, substitution or provenance; otherwise menu composition proceeds from the confirmed meal context.

| Stage | User provides or decides | Local Agent runs automatically | Output |
| --- | --- | --- | --- |
| Start | people, time, equipment, occasion; optionally ingredients or a goal | identifies only meal-changing gaps | up to three short interview questions |
| Gate 1 | confirms, edits or skips the current meal context | uses only confirmed context as constraints | usable meal-design context |
| Candidates | if method, quantity or provenance is wanted: a local recipe directory or permitted source | optionally searches the local source, filters confirmed direct exclusions, then composes 1–3 menus | candidates with separate **Source facts** and **MealYOSU reasoning** |
| Gate 2 | explicitly selects/confirms one menu | emits the strict DTO only now | raw `kitchen_helper_v1` JSON |
| Render | saves JSON and runs one local command | validates and deterministically renders | local HTML Meal Memo |

## Run with zero configuration

Python 3.10+ is enough. No dependency, account or network is required:

```bash
cd path/to/mealyosu-kitchenhelper
python3 -m mealyosu_kitchenhelper.demo \
  --fixture examples/lunch-light.json --out /tmp/kitchen-helper.html
# open the card: macOS `open`, Linux `xdg-open`, Windows `start`
open /tmp/kitchen-helper.html
python3 -m unittest discover -s tests -v
```

## Use with your local Agent

Use `SYSTEM_PROMPT.md` as the system instruction. Make these Skills available to the same Agent:

```text
SKILL.md
skills/preference-interview/SKILL.md
skills/menu-compose/SKILL.md
skills/recipe-retrieve/SKILL.md
skills/selective-eating/SKILL.md  # optional
```

For a single-instruction Agent, paste [PROMPT-BUNDLE.md](PROMPT-BUNDLE.md). For a platform-neutral setup guide, see [QUICKSTART.md](QUICKSTART.md).

The workflow has two explicit gates:

1. The user confirms the everyday meal context before it is used for menu design.
2. The user confirms the final meal plan before the Agent produces a raw, unfenced `kitchen_helper_v1` JSON object.

Save that JSON locally and render it:

```bash
python3 -m mealyosu_kitchenhelper.demo \
  --input /tmp/confirmed-meal.json --out /tmp/kitchen-helper.html
```

The renderer only accepts a confirmed `kitchen_helper_v1` object. It rejects unconfirmed plans, unknown fields, sensitive facts and individual food-safety or health conclusions.

## Browser demo (optional)

[`studio-demo/`](studio-demo/) is a fully static, browser-only mirror of the same validator + renderer. Open it locally or deploy it to any static host:

```bash
open studio-demo/index.html          # macOS
xdg-open studio-demo/index.html      # Linux
start studio-demo/index.html         # Windows
```

Edit or paste a `kitchen_helper_v1` JSON in the demo, click "Render card", and the local renderer produces the same HTML meal memo. The validator still rejects unconfirmed plans, unknown fields, sensitive facts and individual food-safety or health conclusions. Visual style matches the MealYOSU product site.

## Optional local recipe discovery

The package includes no bundled recipe corpus. A user may synchronise a permitted Markdown repository and search it locally before the Agent adapts a method, quantity or timing:

```bash
python3 -m mealyosu_kitchenhelper.recipe_search \
  --source-root /path/to/HowToCook \
  --query "tomato egg" --exclude "sesame" --limit 3
```

The tool performs direct text filtering only. It does not establish ingredient completeness, substitutions or food safety; the original recipe, labels and relevant cross-contact information still need review. See [sources/recipe-sources.yaml](sources/recipe-sources.yaml) for the enabled-source policy.

## What is open, and what is not

- Open: original prompts, Skills, workflow, schema, renderer, synthetic examples and source manifests.
- Not included: production code, user/profile data, credentials, commercial retrieval indexes, hosted Agent configuration or service identifiers.

The code and original examples are Apache-2.0. `MealYOSU` name and logo usage are governed by [TRADEMARK.md](TRADEMARK.md). See [RELEASE-NOTES.md](RELEASE-NOTES.md) for release contents, boundaries and maintenance notes.

## Evidence and boundaries

Synthetic usability scenarios are in [examples/usability-scenario-matrix.md](examples/usability-scenario-matrix.md). Real local-Agent dialogue replays and their limits are recorded in [REAL-DIALOGUE-TEST-REPORT-20260812.md](REAL-DIALOGUE-TEST-REPORT-20260812.md).
