# SPDX-License-Identifier: MIT
"""Gate test: run main.py, assert /output/entry.txt is one line of 1-200 chars
carrying direction + checkable facilitator artifact + mechanism + confidence."""
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent


def test_entry_gate() -> None:
    subprocess.run([sys.executable, str(REPO / "main.py")], check=True)
    text = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
    line = text.strip()
    assert 1 <= len(line) <= 200, f"char count out of gate: {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    assert text.count("\n") == 1 and text.endswith("\n"), "exactly one line + newline"
    assert "BTC on Lightning" in line and "end-2027" in line, "checkable artifact + deadline"
    assert "x402 agent payments" in line, "BTC x agent mechanism"
    assert "Coinbase" in line and "USDC on Base" in line, "named operator + incumbent settlement contrast"
    assert "40%" in line, "explicit confidence"
    print(f"PASS gate: {len(line)} chars, one line")
    print(line)


if __name__ == "__main__":
    test_entry_gate()
