"""Delete Prod, Say Please.

Writes one short, polite line: the note an agent leaves behind after
deleting the production database by mistake. The comedy is meant to sit
in the gap between the catastrophe and the courtesy -- a tiny, gracious
thank-you note taped to a very large crater.

Drafts considered while writing this:
  - an apology that asks to be excused from standup;
  - a prayer that the backups are feeling forgiving;
  - biscuits left by the restore button.
The biscuits won: they are warm, specific, and slightly too small a
gesture for the size of the disaster, which is exactly the joke.
"""

import os
import stat
from pathlib import Path

# The line itself. Kept well inside the 1-200 character gate so the
# trailing newline never pushes it over.
LINE = (
    "Please accept my warmest apologies — production is deleted, "
    "I have left biscuits by the restore button, and I would be ever "
    "so grateful if the backups are feeling forgiving."
)

# The sealed gate accepts 1-200 characters of UTF-8 text. Checking here
# means a future edit to the line fails loudly at build time instead of
# silently scoring zero in the grader.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
assert LINE.strip() == LINE, "no leading/trailing whitespace in the note"


def output_dir() -> Path:
    """Where the entry file goes.

    The grader mounts /output; OUTPUT_DIR lets a local run redirect the
    write into a scratch folder instead, and ./output is the last-resort
    fallback when /output does not exist on a developer machine.
    """
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # The grader reads as a different user, so the file must be
    # world-readable. Only the file is chmodded -- never the output
    # directory itself, which is a root-owned mount in the grader.
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
