"""Entry for 'Name the Final Boss' (make.fun).

Writes a single original final-boss name -- two words, nothing else --
to entry.txt.

The name was chosen for weight when spoken aloud, for memorability,
and for hinting at world-ending scale without explaining itself: the
force that undoes everything the player has fought to save.
"""

import os
import sys


# The entry text itself: a single original final-boss name.
FINAL_BOSS_NAME = "The Unmaking"


class BossName:
    """Holds the chosen final-boss name and its gate checks."""

    def __init__(self, text):
        self.text = text

    def words(self):
        return self.text.split()

    def is_valid(self):
        text = self.text
        return (
            1 <= len(text) <= 60
            and text.strip() == text
            and text.strip() != ""
            and 1 <= len(self.words()) <= 3
        )


class EntryWriter:
    """Writes a BossName to the output directory as entry.txt."""

    FILENAME = "entry.txt"

    def __init__(self, out_dir):
        self.out_dir = out_dir

    def output_path(self):
        return os.path.join(self.out_dir, self.FILENAME)

    def write(self, boss_name):
        if not boss_name.is_valid():
            raise ValueError("boss name fails the 1-60 character, 1-3 word gate")
        os.makedirs(self.out_dir, exist_ok=True)
        path = self.output_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(boss_name.text)
        os.chmod(path, 0o644)
        return path


def build_boss_name():
    return BossName(FINAL_BOSS_NAME)


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    writer = EntryWriter(resolve_output_dir())
    writer.write(build_boss_name())
    return 0


if __name__ == "__main__":
    sys.exit(main())
