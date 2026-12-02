"""Name the Final Boss.

Writes one original final-boss name to /output/entry.txt.

The name is Eschavor: coined from "eschaton", the end of all
things, and the Latin root "vor" (to devour, as in carnivore) --
the devourer waiting at the end of the world. It is built to be
shouted by a narrator and remembered days later: three syllables,
a hard opening, a v in the middle and a resonant -or ending.
Deterministic: the same name is written on every run.
"""

from pathlib import Path

NAME = "Eschavor"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 60
    # characters, not only white space, and the judge brief asks
    # for one to three words and nothing else. Eschavor is one
    # word of eight characters, so it passes with room to spare.
    assert 1 <= len(NAME) <= 60, len(NAME)
    assert NAME.strip() and len(NAME.split()) == 1, NAME
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(NAME, encoding="utf-8")
    print(f"Wrote {NAME!r} to {out}")


if __name__ == "__main__":
    main()
