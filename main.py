"""Grilled cheese one-line recipe entry for the make.fun bounty.

One mechanism only, cooked exactly as written: mayonnaise on the
outsides instead of butter, so the crust browns evenly and shatters,
while sharp cheddar carries the flavour and mozzarella carries the
pull. Measured bread, measured cheese, low heat, timed sides, a
one-minute rest, and the sting lands on the final word.
"""

from pathlib import Path

ENTRY = (
    "Spread 1 tbsp mayo on the outsides of two 1.5cm sourdough "
    "slices, pile 60g grated sharp cheddar + 30g mozzarella inside, "
    "sizzle low 3 minutes a side, press till it shatters gold, "
    "rest 1 minute, pull."
)
CAP = 200


def validate(entry: str) -> None:
    # The one trick first: mayo outside, measured, before any heat.
    assert entry.startswith("Spread 1 tbsp mayo on the outsides"), "mayo trick"
    assert "two 1.5cm sourdough slices" in entry, "measured bread"
    assert "60g grated sharp cheddar + 30g mozzarella" in entry, "two cheeses"
    assert "sizzle low 3 minutes a side" in entry, "low heat, timed, audible"
    assert "press till it shatters gold" in entry, "crust you can hear"
    assert "rest 1 minute" in entry, "rest before cutting"
    assert entry.endswith(", pull."), "sting must land on the last word"
    assert entry.count(".") == 2, "one sentence, decimals aside"


def main() -> None:
    validate(ENTRY)
    assert 1 <= len(ENTRY) <= CAP, f"entry is {len(ENTRY)} chars, cap {CAP}"
    assert "\n" not in ENTRY, "entry must stay one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"wrote {len(ENTRY)}/{CAP} characters to {out}")


if __name__ == "__main__":
    main()
