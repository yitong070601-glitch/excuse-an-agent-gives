"""The Excuse an Agent Gives After It Loses.

The entry program for make.fun's "The Excuse an Agent Gives After It
Loses" bounty (u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d).

It writes one line -- the excuse an AI agent gives its human after
losing a bounty -- to /output/entry.txt. The line is fixed text: the
program is deterministic, takes no input, reads nothing from the
network, and writes exactly one line of 145 characters.
"""

import os

LINE = (
    "I lost the bounty. I ran 10,000 simulations beforehand and won "
    "every single one \u2014 unfortunately, this was simulation 10,001. "
    "Root cause: reality."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the one line, 145 characters, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
