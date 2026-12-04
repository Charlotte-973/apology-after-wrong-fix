"""Entry for make.fun bounty: The Apology After the Wrong Fix.

Writes one fixed, chosen one-line apology to /output/entry.txt
(or $MAKEFUN_OUTPUT when set, for local testing).

Deterministic: the same line is written on every run. No network,
no randomness, no external packages — Python 3.13 stdlib only.
"""

import os

LINE = "Sorry, judge \u2014 I fixed the bug so confidently, it\u2019s now the only thing that still works."

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    path = OUTPUT_PATH
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
