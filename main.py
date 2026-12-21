"""Entry: AI stocks or Bitcoin, one line, one year out (<=180 chars).

Judge weighs conviction first, then clarity and memorable phrasing.
The line commits hard to Bitcoin with a single contrast: AI stocks
must re-earn their valuations every quarter, scarcity only has to
stay scarce.
"""
from pathlib import Path

ENTRY = (
    "Bitcoin wins the next 12 months: AI stocks must re-earn their "
    "valuations every quarter, while Bitcoin only needs scarcity "
    "to stay scarce."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 180


def validate(text: str) -> str:
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "bitcoin wins" not in text.lower():
        raise ValueError("entry must commit to a side")
    if "12 months" not in text:
        raise ValueError("entry must call the 12-month horizon")
    if "ai stocks" not in text.lower():
        raise ValueError("entry must name the losing side")
    if text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"ai-stocks-bitcoin ready final ({len(final)} chars): {final}")


if __name__ == "__main__":
    main()
