"""Grilled cheese one-liner, 200 gate: bread, cheese, fat, low-and-slow, trick. Stdlib only; writes entry.txt."""
import os
from pathlib import Path

ENTRY = 'Spread mayo thin, not butter, edge-to-edge on thick white, fill with grated sharp cheddar and an American slice, griddle low/slow 4 min a side, press once, rest 1 minute — mayo browns, butter burns.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY), ENTRY)

if __name__ == "__main__":
    main()
