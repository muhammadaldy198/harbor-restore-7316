# SPDX-License-Identifier: MIT
"""Run the entrypoint and verify its output text."""

import subprocess
import sys

EXPECTED = "RESTORE_COMPLETE: your finished budget was overwritten by the blank tab still named Budget_final_v2."


def run_entrypoint() -> str:
    completed = subprocess.run([sys.executable, "main.py"], check=True, capture_output=True, text=True)
    assert completed.returncode == 0
    with open("/output/entry.txt", encoding="utf-8") as fh:
        return fh.read()


def check_output() -> None:
    content = run_entrypoint()
    pieces = content.split("\n")
    assert pieces[-1] == "" and len(pieces) == 2, "output must be one newline-terminated line"
    line = pieces[0]
    assert line == EXPECTED, "shipped line changed"
    assert 1 <= len(line) <= 180, "length outside the grader gate"
    assert line == line.strip() and line.strip(), "blank or padded text"
    assert line.count(".") == 1, "more than one sentence"
    assert "!" not in line and "?" not in line, "extra sentence punctuation present"
    words = line.split()
    assert len(words) <= 25, "word cap exceeded"
    assert words[0] == "RESTORE_COMPLETE:", "code must lead"
    assert words[-1] == "Budget_final_v2.", "pivot token must close the line"
    for banned in ("ringgit", "Ringgit", "404", "SYNC_COMPLETE", "mother's TV"):
        assert banned not in line, f"banned fragment present: {banned}"
    print(f"ok: {len(line)} chars, {len(words)} words, one sentence, pivot last")
    print(line)


if __name__ == "__main__":
    check_output()
