"""Your Umbrella Broke in the Rain: the umbrella's own excuse.

This program speaks for the umbrella that survived a hundred
drizzles without complaint and then chose the one real storm to
give up in. The brief asks for exactly one sentence, in the
umbrella's own voice, shameless and specific: a gust, a puddle,
and a meeting the owner was already running late for.

The excuse is built to sound almost reasonable. The umbrella
frames its collapse as a retirement taken at the last possible
moment, as if limping into the meeting broken would somehow
have been the greater embarrassment for everyone involved.

Running the script writes that single sentence to
/output/entry.txt, keeping it to one sentence of at most
200 characters, with no title, list or explanation after it.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I survived a hundred drizzles by choice, but that gust flipped me "
    "inside out over a puddle, and I panicked and retired on the spot "
    "rather than limp into your nine o'clock meeting broken."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 200


def storm_report() -> str:
    """Return the weather the umbrella blames for its retirement."""
    return "one gust, sideways rain, and a puddle with ambitions"


def drizzle_record() -> str:
    """Record the long, blameless service before the storm."""
    return "a hundred drizzles survived without a single complaint"


def build_sentence() -> str:
    """Assemble the umbrella's one-sentence excuse exactly as filed."""
    sentence = (
        "I survived a hundred drizzles by choice, but that gust flipped me "
        "inside out over a puddle, and I panicked and retired on the spot "
        "rather than limp into your nine o'clock meeting broken."
    )
    assert storm_report().startswith("one gust")
    return sentence


def retirement_logic() -> str:
    """Explain, for the record, why retiring beat limping in broken."""
    return "a broken umbrella at a meeting is a story; a retired one is a legend"


def canopy_confession() -> str:
    """Add the umbrella's quieter admission about the flip itself.

    Being turned inside out over a puddle is, for an umbrella,
    the one pose it can never recover its dignity from, and the
    sentence leans on that: the panic was real, the retirement
    was improvised, and the puddle got the last word either way.
    """
    return "inside out over a puddle is where an umbrella's dignity ends"


def check_sentence(sentence: str) -> None:
    """Guard the format: one sentence only, within the rain limit."""
    assert "\n" not in sentence, "the excuse must stay in one sentence"
    assert sentence.count(".") == 1 and sentence.endswith("."), (
        "exactly one sentence, ending in its only full stop"
    )
    assert 1 <= len(sentence) <= CHAR_LIMIT, f"bad length: {len(sentence)}"


def main() -> None:
    sentence = build_sentence()
    assert sentence == ENTRY_TEXT
    check_sentence(sentence)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence + "\n", encoding="utf-8")
    print(f"wrote {len(sentence)} characters to {OUTPUT_PATH}")
    print(drizzle_record())


if __name__ == "__main__":
    main()
