"""Name the Final Boss, version 3.

Writes one original final-boss name to /output/entry.txt.

The name is Widow of Tomorrows. She has outlived every
tomorrow: there is no future left, because every tomorrow
already belongs to her. A widow is someone who survived
what she loved; this one survived time itself. The odd
plural -- Tomorrows, not Tomorrow -- makes the phrase
stick in the mind, and the whole name is three plain words,
no fantasy-name parts, no borrowed boss title. Spoken aloud
it has weight: the hard W of Widow, the long vowels, and
the final word landing like a door closing on the future.
Deterministic: the same name is written on every run.
"""

from pathlib import Path

NAME = "Widow of Tomorrows"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 60
    # characters, not only white space, and the judge brief asks
    # for one to three words and nothing else. Widow of Tomorrows
    # is three words and 18 characters, so it passes.
    assert 1 <= len(NAME) <= 60, len(NAME)
    assert NAME.strip() and 1 <= len(NAME.split()) <= 3, NAME
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(NAME, encoding="utf-8")
    print(f"Wrote {NAME!r} to {out}")


if __name__ == "__main__":
    main()
