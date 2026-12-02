#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line: the excuse an alarm clock gives its owner for
letting them sleep in. The clock rang, the owner snoozed it fourteen
times, and the clock is done taking the blame. Stdlib only,
deterministic, plain ASCII.
"""
import os

LINE = "I rang at 7. You snoozed me 14 times. At some point, that's on you."

# The gate allows 1-100 characters, a single line, the excuse itself.
assert 1 <= len(LINE) <= 100, "line out of gate"
assert "\n" not in LINE, "line out of gate"

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
