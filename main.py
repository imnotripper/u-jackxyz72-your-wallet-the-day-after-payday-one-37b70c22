"""Print one honest line from a wallet the day after payday."""

import os

LINE = (
    "You promised me we'd save this month, then spent $96 on a houseplant "
    "named Kevin and $40 on a pot so Kevin wouldn't 'feel temporary.'"
)


def main() -> None:
    assert LINE.strip() == LINE and LINE.strip(), "line must be non-blank, unpadded"
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == LINE


if __name__ == "__main__":
    main()
