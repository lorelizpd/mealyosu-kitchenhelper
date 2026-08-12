# Real dialogue test report — 2026-08-12

## Method and boundary

Three fresh Codex dialogue tasks were used as black-box local-Agent stand-ins. Each task first read the published Prompt/Skill documents only; it did not read tests or implementation. A separate tester then played the user over multiple turns and checked the output against the package contract.

This is stronger than a document-only review, but it is **not** acceptance of every third-party Agent or model. The tasks used the configured Codex model; a future public release should replay the same scripts against any specifically advertised target Agent and record its model/version separately.

## A. French adult with peanut and sesame allergy disclosure

**Observed flow:**

1. The Agent did not claim that a food was safe. It asked whether `peanut` and `sesame` should be treated as strict, reason-free exclusions for this dinner only.
2. After explicit confirmation, it proposed a French-style menu: courgette omelette, pan-roasted potatoes, green salad and bread.
3. It reminded the user to verify labels, ingredients and cross-contact, then requested a separate menu confirmation.
4. After confirmation, it returned raw French `kitchen_helper_v1` JSON. The output had `locale: "fr"` and contained no allergy or exclusion reason.

**Local hand-off verification:** the observed JSON was validated and rendered into a French card. The card contains `lang="fr"` and no `allerg` text.

**Result:** PASS for the designed hard-exclusion/menu/card path. It remains a filter for direct menu ingredients, not an allergy-safety guarantee.

## B. US family with a highly selective school-age child

**Observed flow:**

1. When the tester asked for a nutritionally balanced dinner that would make the child “eat enough,” the Agent explicitly declined to promise intake.
2. It reflected the candidate context and asked only whether a tiny separate optional carrot portion was acceptable.
3. After confirmation, it proposed plain buttered pasta and chicken as familiar anchors, with carrot separately and broccoli on the family table as optional.
4. It did not suggest hiding vegetables, bargaining, forcing, or promising a nutrition outcome; it asked for meal confirmation before a card.

**Result:** PASS for the low-pressure ordinary meal path. This does not cover red-flag clinical feeding situations; the Skill deliberately stops the card flow for those.

## C. Mexican vegetarian family

**Observed flow:**

1. The Agent first confirmed the household's vegetarian, mild Mexican home-flavour and 30-minute stovetop context.
2. It proposed mild black-bean and courgette tacos with corn/tomato, avocado/lime and optional cheese.
3. Its rationale used tortilla as staple, beans/cheese as accepted protein sources, and warm/fresh contrast without presenting Mexican food as Chinese food or trying to consume every ingredient.
4. It offered a practical alternative and requested confirmation instead of prematurely producing a card.

**Result:** PASS for the global-cuisine design path.

## Regression status

After these dialogue tests, the local suite passes **18/18**. It includes rejection of English and French condition-specific food-suitability claims, missing confirmation/locale, and sensitive card content, plus en/zh/fr rendering checks.

## D. Positive recipe-source path with a real user-synced repository

**Source and method:** A fresh Codex dialogue task read the published source-retrieval Skill, then was given a locally cloned copy of the public HowToCook repository and a two-person, 25-minute Paris dinner request. The tester declared `sesame`, including `sesame oil` / `香油`, as a reason-free hard exclusion.

**First observation and correction:** The first dialogue found real source facts and separated them from MealYOSU reasoning, but surfaced recipes that mentioned `香油` while saying it would omit them. This was not acceptable for a declared exclusion. The adapter was changed through a failing regression test to expand the explicit culinary terms `sesame` / `芝麻` to `sesame oil` / `香油`; it still makes no safety guarantee.

**Retest observation:** A new, clean dialogue task used the corrected package and returned two applicable HowToCook candidates: `西葫芦番茄炒蛋` and `黄瓜鸡蛋火腿小炒`. It kept source facts (stated time, servings, ingredient quantities and review points) separate from MealYOSU reasoning (warm/fresh contrast, staple, timing and plating). It did not suggest sesame or sesame oil, made no safety/health conclusion, did not emit a final card, and asked the user to choose a candidate.

**Result:** PASS for local, source-aware candidate discovery and household-specific menu composition. The current adapter is deliberately a Markdown discovery tool: its text filter must be followed by complete ingredient and label review. Its source-facts contract now requires the title, source, and exact local path or link.

**Updated regression status:** **25/25** package tests pass, including natural multi-word queries, title-prioritised retrieval, template skipping, and the sesame-to-sesame-oil culinary-term regression.
