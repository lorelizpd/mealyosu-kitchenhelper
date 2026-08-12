"""Render one already-confirmed Kitchen Helper fixture without a network call."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .render import render_card
from .validate import validate


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a local Kitchen Helper meal card.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--fixture", help="Path to the included synthetic fixture JSON")
    source.add_argument("--input", help="Path to a confirmed kitchen_helper_v1 JSON from a local Agent")
    parser.add_argument("--out", required=True, help="Destination HTML path")
    args = parser.parse_args()
    source_path = Path(args.input or args.fixture)
    memo = json.loads(source_path.read_text(encoding="utf-8"))
    output = Path(args.out)
    output.write_text(render_card(validate(memo)), encoding="utf-8")
    print(f"Rendered local card: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
