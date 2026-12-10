"""The Houseplant's Long Memory — one line of botanical guilt.

This entry is a single sentence-length note from a houseplant to the human
who owns it. The whole joke rests on memory: a plant cannot leave, cannot
complain out loud, and cannot water itself, so the only weapon it has is
remembering. Every missed watering, every vacation, every newer and
greener plant gets filed away, and the line below is the moment the filing
cabinet opens.

When I drafted candidates, the ones that begged ("please water me") felt
weak, because begging lets the owner feel needed. The sharper angle is
ranking: the plant calmly lists everything the owner *did* remember — a
cat, a sourdough starter, even an ex's birthday — and then points out
where it landed in that hierarchy. A sourdough starter is, literally, a
jar of flour and water that gets fed on schedule. Being outranked by one
is the sting.

The closing image does the quiet work. A neglected plant does not announce
that it is dying; it just slowly changes color, the way a forgotten cup
of tea goes dull on a windowsill. That is the register I wanted: dry,
specific, and impossible to argue with.

Running this file writes the line to entry.txt inside the directory named
by the MAKEFUN_OUTPUT_DIR environment variable (falling back to /output),
creating the directory first if it does not exist yet. It also prints the
line and its character count so a human can eyeball the 200-character
budget without opening the output file.
"""

import os

# The entry itself. One line only — the guilt has to arrive in a single
# breath, the way it would if the plant could talk while you walk past it
# with the watering can, again, on your way to somewhere else. The lone
# word "Twice." is doing the long-memory work: this is not one forgotten
# week, it is years of being outranked, and the plant counted.
ENTRY_LINE = (
    "No, don't apologize. You remembered the cat, the sourdough starter, "
    "and your ex's birthday. Twice. I was only the living thing by the "
    "window, quietly turning the color of old tea."
)

# Hard ceiling from the bounty rules. Kept as a named constant so the
# assertion below reads like the rule it enforces.
MAX_CHARACTERS = 200


def write_entry() -> str:
    """Write ENTRY_LINE to entry.txt and return the path written."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The output directory may not exist on a fresh runner, and a plant
    # that has waited this long should not crash over a missing folder.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    return entry_path


def main() -> None:
    # Fail loudly during development rather than quietly at judging time:
    # if a future edit pushes the line over budget, this trips immediately.
    assert len(ENTRY_LINE) <= MAX_CHARACTERS, (
        f"entry is {len(ENTRY_LINE)} characters, over the "
        f"{MAX_CHARACTERS}-character limit"
    )
    assert "\n" not in ENTRY_LINE, "entry must stay on one line"

    entry_path = write_entry()
    print(ENTRY_LINE)
    print(f"({len(ENTRY_LINE)} characters, written to {entry_path})")


if __name__ == "__main__":
    main()
