"""Fridge Light entry: one line from the light that saw it all at 3 a.m."""

from pathlib import Path

ENTRY = (
    "3:07 a.m.: he ate the last beef rendang cold, whispered "
    "'just checking it hadn't turned,' blamed his sister at breakfast "
    "— his chin confessed under me."
)


def main() -> None:
    assert len(ENTRY) <= 160, len(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
