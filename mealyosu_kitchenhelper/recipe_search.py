"""Search a user-synced Markdown recipe source without network access.

This is deliberately a discovery helper, not an ingredient-safety engine.
Every candidate requires the user/Agent to review its full ingredient list.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

CULINARY_EXCLUSION_ALIASES = {
    "sesame": ("sesame", "sesame oil", "芝麻", "香油"),
    "芝麻": ("芝麻", "香油", "sesame", "sesame oil"),
    "sésame": ("sésame", "huile de sésame", "sesame", "sesame oil", "芝麻", "香油"),
}


def title_for(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback.replace("-", " ").replace("_", " ")


def search(source_root: Path, query: str | list[str], exclusions: list[str], limit: int) -> dict:
    query_text = " ".join(query) if isinstance(query, list) else query
    query_terms = [term.strip().lower() for term in query_text.split() if term.strip()]
    excluded_terms = []
    for exclusion in exclusions:
        normalized_exclusion = exclusion.strip().lower()
        if not normalized_exclusion:
            continue
        for term in CULINARY_EXCLUSION_ALIASES.get(normalized_exclusion, (normalized_exclusion,)):
            if term not in excluded_terms:
                excluded_terms.append(term)
    candidates = []
    for recipe_path in sorted(source_root.rglob("*.md")):
        if "template" in {part.lower() for part in recipe_path.relative_to(source_root).parts}:
            continue
        text = recipe_path.read_text(encoding="utf-8", errors="replace")
        normalized = text.lower()
        if query_terms and not all(term in normalized for term in query_terms):
            continue
        if any(term in normalized for term in excluded_terms):
            continue
        title = title_for(text, recipe_path.stem)
        title_normalized = title.lower()
        title_matches = sum(term in title_normalized for term in query_terms)
        candidates.append({
            "title": title,
            "local_path": str(recipe_path.relative_to(source_root)),
            "excerpt": " ".join(line.strip() for line in text.splitlines() if line.strip())[:360],
            "_rank": title_matches,
        })
    candidates.sort(key=lambda item: (-item["_rank"], item["local_path"]))
    candidates = candidates[:limit]
    for candidate in candidates:
        candidate.pop("_rank")
    return {
        "candidates": candidates,
        "direct_exclusions_applied": excluded_terms,
        "ingredient_review_required": True,
        "notice": "Text matching cannot establish allergen safety, substitutions, or complete ingredient coverage.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Search a user-synced Markdown recipe source locally.")
    parser.add_argument("--source-root", required=True, help="Path to a user-synced recipe repository")
    parser.add_argument(
        "--query",
        nargs="*",
        default=[],
        help="Terms that must occur in a candidate; quotes are optional",
    )
    parser.add_argument("--exclude", action="append", default=[], help="Direct ingredient term to filter; repeat as needed")
    parser.add_argument("--limit", type=int, default=5, help="Maximum candidates (1–10)")
    args = parser.parse_args()
    if not 1 <= args.limit <= 10:
        parser.error("--limit must be between 1 and 10")
    source_root = Path(args.source_root)
    if not source_root.is_dir():
        parser.error("--source-root must be an existing directory")
    print(json.dumps(search(source_root, args.query, args.exclude, args.limit), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
