# MealYOSU Kitchen Helper — Release notes v0.2.3

Release date: 2026-08-12

## What this release contains

- Portable system prompt, Skills and platform-neutral workflow.
- Bilingual entry points (English and Chinese) plus an executable Mermaid architecture diagram that marks user inputs, user confirmation gates, automatic Agent nodes and DTO/HTML outputs.
- `USAGE.md`: a capability-based guide for one-instruction chatbots, Skill-native local Agents, optional local card rendering and optional local recipe sources.
- Local-only, dependency-free JSON validation and HTML card rendering.
- Optional local recipe-source discovery for user-synchronised, permitted Markdown repositories.
- Synthetic examples, automated contract tests, and a real-dialogue test report.

## Deliberately absent

This package intentionally contains no production source code, user/profile data, screenshots, credentials, domains, BFF/MCP/Managed-Agent configuration, commercial retrieval index, or hosted-service identifier. It does not connect to any website, external API, MCP server, database or hosted service.

## Release checks completed

- Package test suite: `26/26` passing (run with `python3 -m unittest discover -s tests -v`).
- Real local-source dialogue regression: recorded in `REAL-DIALOGUE-TEST-REPORT-20260812.md`.
- Public source policy: `sources/recipe-sources.yaml`; only user-synchronised HowToCook is enabled. Resources with unknown redistribution terms remain link-only.

## Maintenance notes for repository owners

1. Keep `LICENSE` as Apache-2.0 and retain `NOTICE` and `TRADEMARK.md`.
2. Do not enable GitHub Pages or attach a hosted demo until its content and privacy boundary have been reviewed separately.
3. Enable the normal repository security features available to the owner (secret scanning and dependency alerts).
4. The public README must remain clear that this is not medical or food-safety advice, and that source filtering is not a safety guarantee.

## Verification commands

```bash
python3 -m unittest discover -s tests -v
python3 -m mealyosu_kitchenhelper.demo \
  --fixture examples/lunch-light.json --out /tmp/kitchen-helper.html
```

Expected: all tests pass and `/tmp/kitchen-helper.html` is created without credentials or network access.
