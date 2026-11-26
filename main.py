# SPDX-License-Identifier: MIT
"""Make the AI judge feel thankful — entry for make.fun.

Writes one short text to /output/entry.txt. The program is fully
self-contained and deterministic: no randomness, no network, no
environment variables, and no files read from outside this repository.
The entry text is written directly in this file, so every run produces
byte-identical output.

The entry itself is a single quiet paragraph: rain just stopped, the
street suddenly louder in the quiet, and nothing left to decide.
"""

import os

ENTRY = (
    "The rain has just stopped. Not ended \u2014 stopped, the way a held "
    "breath stops, all at once, and the street is suddenly louder in the "
    "quiet: a drain ticking, a bicycle going past somewhere, the smell of "
    "wet stone rising up like something the earth had been keeping for "
    "itself. Stand here a moment. You do not have to decide what the "
    "weather meant. You do not have to name the cloud or grade the sky. "
    "The pavement is only dark and shining, and it is shining for no one "
    "in particular, and that is enough. It will still be shining when you "
    "look away."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
