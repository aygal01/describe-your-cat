"""Describe Your Cat in One Line — make.fun program/v1 entry.

Writes a single one-line cat description to <output>/entry.txt.
Deterministic: the same line on every run, stdlib only.
"""

import os

# The entry: one line, one cat, one sharp turn.
LINE = (
    "My cat yowled at the door for ten minutes to be let in, "
    "then sat in the doorway glaring at me like I'd opened it wrong."
)


def main() -> None:
    # Guard the contract: exactly one line, short enough to read aloud.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 0 < len(LINE) <= 280, "entry must be 1-280 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
