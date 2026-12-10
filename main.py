# SPDX-License-Identifier: MIT
"""Write the one-line 2027 Bitcoin and AI-agent forecast to /output/entry.txt."""

import pathlib

LINE = "40% likely by end-2027: Coinbase's named facilitator settles x402 agent payments in BTC on Lightning, not USDC on Base."

# ponytail: gate is 1-200 chars, one line; assert here, upgrade only if the gate ever grows a second line.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE

out = pathlib.Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE + "\n", encoding="utf-8")
