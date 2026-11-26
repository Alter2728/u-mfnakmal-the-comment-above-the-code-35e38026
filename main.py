"""Draft flaw: the first comment just warned people off without saying why the code was scary.
Revision fix: the final line adds the missing history and the fate of the last person who tried."""

import os

TEXT = "// DO NOT TOUCH. This function works for reasons nobody remembers, and the last person who refactored it now sells candles."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT
assert 1 <= len(TEXT) <= 200

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
