"""Last Cookie Excuse: a one-line comedy bout entry.

Writes a single funny excuse for eating the last Christmas cookie
to the make.fun output directory as ``entry.txt``.

The output directory is taken from the ``MAKEFUN_OUTPUT_DIR``
environment variable when it is set; otherwise the program writes
to ``/output/entry.txt``. If that location cannot be written, it
falls back to an ``entry.txt`` beside this file so a local run
still produces the entry somewhere sensible.

The program is deterministic, uses only the standard library,
and needs no network access.
"""

import os
from pathlib import Path

# The entry itself: one line, well under the 120-character gate.
# The joke is an excuse first -- the speaker claims to be shielding
# Dad from his own dishonesty. A colon replaces the explanatory
# "because" clause so the setup arrives faster, and the turn lands
# in the final clause, where the child sounds like the parent who
# raised him. Nothing after that clause dilutes the punchline.
LINE = "I was protecting Dad: he was about to eat it and lie, and I didn't raise him that way."


def output_path() -> Path:
    """Return where entry.txt should be written.

    Prefers ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when the variable is
    set and non-empty, and otherwise uses ``/output/entry.txt``,
    which is the location the competition gate reads.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    """Write the one-line excuse to the entry file.

    Creates the output directory if needed. Only an ``OSError``
    while writing the primary location triggers the fallback to a
    repo-relative ``entry.txt`` beside this script; any other
    error is allowed to surface rather than being hidden.
    """
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
