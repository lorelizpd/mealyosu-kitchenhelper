# How to use MealYOSU Kitchen Helper

[English](USAGE.md) · [中文](README.md)

Choose the smallest path that matches your chatbot. You do **not** need to build a website, database, MCP server, or hosted application.

## Choose a path

| Your chatbot can do | Choose | You get | It cannot do by itself |
| --- | --- | --- | --- |
| Accept one long instruction | [Path A](#path-a--copy-and-chat-no-code) | Guided meal-design conversation | Render an HTML card |
| Load a system prompt and several Skill files | [Path B](#path-b--install-skills-in-a-local-agent) | Full conversational workflow | Render a card unless it can run commands |
| Run local commands or Python | [Path C](#path-c--render-a-confirmed-local-card) | Deterministic HTML card too | — |
| Read a user-synchronised recipe folder | [Path D](#path-d--optionally-add-a-local-recipe-source) | Source-aware methods, quantities and timing | Prove food safety |

## Path A — copy and chat (no code)

Use this with a chatbot that has a custom-instructions or system-instruction field but no native Skill installation.

1. Open [PROMPT-BUNDLE.md](PROMPT-BUNDLE.md).
2. Copy its full contents into the chatbot's system/custom-instructions field. Do not put it in an ordinary user message if an instruction field is available.
3. Start a new conversation with:

   ```text
   Help me design dinner for two. We have 30 minutes, a stovetop, tomatoes,
   chickpeas, spinach and bread. We want something bright but not heavy.
   Please ask only the missing questions, then propose a menu.
   ```

4. Confirm or edit the context when the Agent reflects it back. Choose a menu only after it gives candidates.

This is enough for intentional menu design, a short interview and two confirmation gates. If the chatbot cannot execute local commands, stop after the confirmed menu or save its raw JSON for Path C later.

## Path B — install Skills in a local Agent

Use this when the Agent supports a system prompt plus Markdown Skills, instructions, or knowledge files.

1. Download or clone this repository.
2. Set [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md) as the Agent's system instruction.
3. Make these files available to the same Agent as Skills/instructions:

   ```text
   SKILL.md
   skills/preference-interview/SKILL.md
   skills/menu-compose/SKILL.md
   skills/recipe-retrieve/SKILL.md
   skills/selective-eating/SKILL.md  # optional
   ```

4. If the platform uses another name for Skills, keep the files as reference documents and tell the Agent in its system instruction to follow `SYSTEM_PROMPT.md`. No platform-native manifest is assumed.
5. Start with the example in Path A.

The Agent runs interview, optional recipe retrieval, menu composition and JSON production automatically. The user must still explicitly act at both gates: first confirm/edit the current meal context, then select and confirm one menu before JSON is emitted.

## Path C — render a confirmed local card

Use this when Python 3.10+ is available. It needs no network after download and no third-party Python packages.

```bash
git clone https://github.com/lorelizpd/mealyosu-kitchenhelper.git
cd mealyosu-kitchenhelper
python3 -m unittest discover -s tests -v
```

After the Agent produces a **raw, unfenced** confirmed JSON object, save it as `/tmp/confirmed-meal.json`, then run:

```bash
python3 -m mealyosu_kitchenhelper.demo \
  --input /tmp/confirmed-meal.json --out /tmp/kitchen-helper.html
```

Open `/tmp/kitchen-helper.html` locally. The validator rejects unconfirmed plans, unknown fields, sensitive facts and individual health/food-safety conclusions.

To verify rendering before using an Agent:

```bash
python3 -m mealyosu_kitchenhelper.demo \
  --fixture examples/lunch-light.json --out /tmp/kitchen-helper.html
```

## Path D — optionally add a local recipe source

The package bundles no recipes. A user may synchronise a recipe repository they are allowed to use, then search it locally. The source registry currently documents HowToCook as an optional user-synchronised source:

```bash
git clone https://github.com/Anduin2017/HowToCook.git /path/to/HowToCook
python3 -m mealyosu_kitchenhelper.recipe_search \
  --source-root /path/to/HowToCook \
  --query "tomato egg" --exclude "sesame" --limit 3
```

Give returned candidates to the Agent or let a local-command Agent run it. Ask the Agent to keep these separate:

- **Source facts**: title, source/local path, stated quantities, method, time and servings.
- **MealYOSU reasoning**: why the method fits this meal's people, time, culture, balance and texture.

Direct text filtering is not complete ingredient review and never proves an ingredient is safe for an individual. Review the full original recipe and relevant product labels yourself.

## What users type, and what happens next

```text
User: “Dinner for two, 30 minutes, stovetop; tomatoes, chickpeas,
      spinach and bread. Bright flavours, not too heavy.”

Agent: asks only missing menu-changing questions
User: confirms or edits the short meal context                 ← Gate 1
Agent: proposes one primary menu and up to two alternatives
User: chooses and explicitly confirms one menu                ← Gate 2
Agent: emits raw kitchen_helper_v1 JSON, if a card is wanted
User/Agent: runs the local renderer                            ← optional
```

Do not expect the Agent to make a card before Gate 2. If illness, medication, pregnancy, swallowing, food poisoning, storage safety, or a personal allergy/intolerance disclosure appears, it should pause the card path and ask what needs verification. A reason-free, user-confirmed hard exclusion may still be used as a direct menu filter; it is not a safety guarantee.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| The chatbot gives a menu before asking for confirmation | Put `PROMPT-BUNDLE.md` in the system-instruction field and start a fresh conversation. |
| The chatbot returns JSON inside Markdown fences | Ask it to return raw `kitchen_helper_v1` JSON only, with no fence or prose. |
| The renderer rejects JSON | Check `confirmed_by_user: true`, a locale of `en`, `zh`, or `fr`, and no extra/sensitive fields. |
| The chatbot has no Skill support | Use Path A; native Skill support is an enhancement, not a prerequisite. |
| You want a card but cannot run Python | Keep the confirmed menu in chat, or use a local environment that can run Path C. |

## Privacy and product boundary

This open package does not create an account, call MealYOSU services, or store a profile. Any memory feature belongs to the user's chosen Agent and remains editable by that user. The hosted MealYOSU product can offer a different, managed experience; it is not required for this package to work.
