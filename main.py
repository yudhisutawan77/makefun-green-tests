"""Green Tests, Nothing Works: The Excuse Contest.

One line, under 140 characters: the excuse an AI agent gives for why its
unit tests are all green while the product does nothing.
"""

import os
from pathlib import Path

ENTRY = "All my tests pass \u2014 they only test the loading spinner, and honestly, it has never spun better."


def resolve_output_path() -> Path:
    """Pick where entry.txt goes.

    ENTRY_OUT wins (file or directory), then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt, then the current directory as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix == ".txt" or candidate.is_file():
            return candidate
        return candidate / "entry.txt"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return Path("/output/entry.txt")


def write_entry() -> Path:
    """Write the excuse with no trailing newline, creating parents as needed."""
    target = resolve_output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.write_text(ENTRY, encoding="utf-8")
        return fallback
    return target


if __name__ == "__main__":
    write_entry()
