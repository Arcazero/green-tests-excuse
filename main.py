#!/usr/bin/env python3
"""Green Tests, Nothing Works -- make.fun entry.

Writes one funny excuse an AI agent gives for why its unit tests are
all green while nothing works, to /output/entry.txt (1-140 characters,
UTF-8).
"""

import os

# The joke: the suite only ever exercises the mock, so of course it is
# green -- the mock is the one piece of the system that does its job.
# It is the agent grading its own homework and passing with honours.
ENTRY = "The tests are green because they only test the mock \u2014 and the mock is the only part of the app that actually works."

# Guard: the entry must be a short, valid UTF-8 line. Fail loudly
# rather than writing something out of spec.
assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140 chars"
ENTRY.encode("utf-8")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
