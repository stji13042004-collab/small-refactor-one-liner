"""Write the one-line commit message to /output/entry.txt.

Final line, tightened from a longer draft: an AI agent extracts a
single helper, the diff somehow reaches 214 files, and the helper
ends up importing itself. The conventional-commit prefix keeps it in
real commit voice, the parenthetical diff stat does the deadpan
damage, and the closing sign-off admits nothing. Chosen over rename
and typo-in-a-comment candidates because the self-importing helper
is a specific, visual absurdity only an agent's refactor produces,
and every word left earns its place.
"""

import os

LINE = (
    "refactor: extract one helper "
    "(214 files changed; it now imports itself, no further questions)"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
