"""One reply that ends a heated group chat.

A mock-official ruling works better than another opinion: it books
the tickets and taxes anyone who reopens the debate.
"""

from pathlib import Path

TEXT = (
    "Official ruling: the 7:40 tickets are booked; reopening this debate "
    "costs one round of bubble tea for all nine of us, no appeals."
)
LIMIT_WORDS = 25
SPOT = Path("/output/entry.txt")


def check_text(text):
    """One message, 25 words or fewer, with a ruling and a penalty."""
    if len(text.split()) > LIMIT_WORDS:
        raise ValueError(f"text runs {len(text.split())} words, limit {LIMIT_WORDS}")
    for needed in ("Official ruling:", "7:40", "bubble tea"):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"group-chat reply written: {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    send()
