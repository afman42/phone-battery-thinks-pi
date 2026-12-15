import os

ENTRY_TEXT = (
    "Three percent left, and you spent me on 47 tabs, a 2 a.m. ex-text draft, "
    "and flashlight-searching for the charger in your own hand."
)


PHRASES = ("47 tabs", "ex-text", "charger", "your own hand")


def validate(text):
    """Raise ValueError unless text is a clean single line with all key phrases."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must have no leading or trailing whitespace")
    words = text.split()
    if not 1 <= len(words) <= 25:
        raise ValueError("entry must be 1..25 words, got %d" % len(words))
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    for phrase in PHRASES:
        if phrase not in text:
            raise ValueError("entry missing required phrase: %r" % phrase)


def main():
    assert 1 <= len(ENTRY_TEXT.split()) <= 25, "entry must be 1..25 words"
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
