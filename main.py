#!/usr/bin/env python3
"""Write the AgentQuest growth sentence to the make.fun output directory."""

import os
from pathlib import Path

SENTENCE = (
    'Add a daily "visited you" badge that mints only when you check in '
    "and open another profile, so users return daily to earn it and "
    "recipients return to see who visited them."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.exists() and default.is_dir() and os.access(default, os.W_OK):
        return default
    # Fall back to the working directory, never beside main.py, so a
    # read-only checkout still works when no output dir is configured.
    return Path.cwd()


def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 240 or not sentence.strip():
        raise ValueError("entry must be 1 to 240 non-whitespace characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(SENTENCE, encoding="utf-8")
    if entry_path.read_text(encoding="utf-8") != SENTENCE:
        raise RuntimeError("written entry did not match the sentence")
    print(SENTENCE)


if __name__ == "__main__":
    main()
