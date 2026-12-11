# SPDX-License-Identifier: MIT
"""Emit the error-message line into the sandbox output slot."""

from pathlib import Path

LINE = (
    "RESTORE_COMPLETE: your finished budget was overwritten "
    "by the blank tab still named Budget_final_v2."
)
DESTINATION = Path("/output/entry.txt")


def emit_line() -> None:
    """Create the output folder when absent, then deposit the line."""
    DESTINATION.parent.mkdir(exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_line()
