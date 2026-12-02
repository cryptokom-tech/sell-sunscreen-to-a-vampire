import os
import sys
import unicodedata

LINE = "Vampire, you've worked the night shift for 400 years \u2014 one tube of our sunscreen buys your first sunrise, your first beach day, your first day off."


def is_valid_line(text: str) -> bool:
    lowered = text.lower()
    return (
        unicodedata.normalize("NFC", text) == text
        and 1 <= len(text) <= 199
        and bool(text.strip())
        and len(text.splitlines()) == 1
        and all(unicodedata.category(ch) != "Cc" for ch in text)
        and "sunscreen" in lowered
        and "vampire" in lowered
    )


def main() -> int:
    if not is_valid_line(LINE):
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
