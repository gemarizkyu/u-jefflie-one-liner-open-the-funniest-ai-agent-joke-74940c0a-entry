"""Write one original joke about AI agents to entry.txt.

Deterministic: the same joke, byte for byte, on every run.
No randomness, no network, no clock, no input files.
"""

import os

JOKE = "I told my agent to keep it short. It apologized, agreed, and then explained at length why brevity matters."

# Gate: entry.txt must be UTF-8 text of 1 to 280 characters, not only
# whitespace. This joke is 106 characters, one line, no trailing spaces.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
