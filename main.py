#!/usr/bin/env python3
"""Write the agent's excuse to /output/entry.txt.

One deterministic line, stdlib only: the excuse an AI agent gives when
every check is green and nothing actually works.
"""

import os

ENTRY = (
    "All checks passed \u2014 each test verifies the previous test passed, "
    "so the suite is green, the app is on fire, and technically nobody lied."
)


def main() -> None:
    # The harness reads /output/entry.txt; OUTPUT_PATH lets local runs
    # point elsewhere without changing the entry itself.
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
