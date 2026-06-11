#!/usr/bin/env python3
"""
LinkedIn Carousel Pipeline - CLI Generator

Usage:
    python generate.py slides/agentic_ai_bfsi.yaml
    python generate.py slides/agentic_ai_bfsi.yaml --out outputs/my_carousel.pdf
    python generate.py --list-themes
"""

import argparse
import os
import sys
import yaml

from carousel.generator import generate_carousel
from carousel.themes import THEMES


def main():
    parser = argparse.ArgumentParser(
        description="Generate a LinkedIn carousel PDF from a YAML slide config."
    )
    parser.add_argument(
        "config",
        nargs="?",
        help="Path to a YAML slide config file (e.g. slides/agentic_ai_bfsi.yaml)",
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Output PDF path. Defaults to outputs/<config_stem>.pdf",
    )
    parser.add_argument(
        "--list-themes",
        action="store_true",
        help="List all available themes and exit.",
    )

    args = parser.parse_args()

    if args.list_themes:
        print("\nAvailable themes:\n")
        for key, theme in THEMES.items():
            print(f"  {key:<14}  {theme['name']}")
        print()
        sys.exit(0)

    if not args.config:
        parser.print_help()
        sys.exit(1)

    if not os.path.exists(args.config):
        print(f"Error: config file not found: {args.config}")
        sys.exit(1)

    with open(args.config, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    # Determine output path
    if args.out:
        output_path = args.out
    else:
        stem = os.path.splitext(os.path.basename(args.config))[0]
        output_path = os.path.join("outputs", f"{stem}.pdf")

    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

    print(f"Generating carousel...")
    print(f"  Config : {args.config}")
    print(f"  Theme  : {config.get('theme', 'bfsi')}")
    print(f"  Slides : {len(config.get('slides', []))}")
    print(f"  Output : {output_path}")

    result = generate_carousel(config, output_path)

    size_kb = os.path.getsize(result) / 1024
    print(f"\nDone. PDF written to: {result} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
