"""VacuumDatingBio: the funniest dating-app bio a robot vacuum could post.

The entry is a single line of text. The program writes it, byte for byte,
to /output/entry.txt so the competition gate can read it.
"""

import sys
from pathlib import Path

# The entry: one line, a dating-app bio written by the vacuum itself.
# Drafted from ten candidates, ranked against the published judge brief,
# and picked for the punchline landing at the very end.
ENTRY = (
    "Let's skip the small talk. You drop the Cheez-Its, "
    "I make a frantic two-hour zigzag toward them, "
    "and we end up spooning in the charging dock."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")

# The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space, on a single line. Fail loudly instead of
# submitting an entry the gate would refuse.
MAX_CHARS = 160


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def main() -> int:
    validate(ENTRY)
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
