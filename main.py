#!/usr/bin/env python3
"""Write one original funny line about daily life with AI assistants."""

import os

ENTRY = (
    "My AI apologizes so politely for hallucinating that I end up "
    "comforting it: 'No, no — your fake citation was lovely.'"
)


def main() -> None:
    # Guard the brief's 1-140 character limit so a future edit to ENTRY
    # can never silently produce an invalid submission.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
