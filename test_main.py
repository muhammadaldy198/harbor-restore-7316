# SPDX-License-Identifier: MIT
"""Contract checks: gate shape, sentence cap, word cap, pivot-last."""

import subprocess
import sys
from pathlib import Path

OUTPUT_SLOT = Path("/output/entry.txt")
WANTED = (
    "RESTORE_COMPLETE: your finished budget was overwritten "
    "by the blank tab still named Budget_final_v2."
)


def produce_and_read() -> str:
    subprocess.run([sys.executable, "main.py"], check=True)
    return OUTPUT_SLOT.read_text(encoding="utf-8")


def verify_contract() -> None:
    raw = produce_and_read()
    body = raw[:-1] if raw.endswith("\n") else raw
    assert raw.endswith("\n") and raw.count("\n") == 1, "exactly one trailing newline"
    assert body == WANTED, "line drifted from the shipped text"
    assert 0 < len(body) <= 180, "character gate breached"
    assert len(body.encode("utf-8")) <= 180, "byte gate breached"
    assert body.strip(), "not only white space"
    assert body.isprintable() and "\t" not in body, "printable prose only"
    assert body.count(".") == 1 and body.endswith("."), "one sentence terminator"
    assert "!" not in body and "?" not in body, "no extra sentence punctuation"
    assert len(body.split()) <= 25, "word cap breached"
    assert body.startswith("RESTORE_COMPLETE:"), "error code leads the line"
    assert body.endswith("Budget_final_v2."), "closing mechanism intact"
    assert body.split()[-1] == "Budget_final_v2.", "final token as designed"
    assert "Ringgit" not in body and "ringgit" not in body, "incumbent template leaked"
    assert "mother's TV" not in body and "SYNC_COMPLETE" not in body, "redo4 text leaked"
    assert "404" not in body, "generic error code used"
    print(f"PASS contract: {len(body)} chars, {len(body.split())} words, single sentence, pivot-last")
    print(body)


if __name__ == "__main__":
    verify_contract()
