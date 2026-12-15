"""Quick Fix entry: validate the one-line update and write it to /output/entry.txt."""
import os

ENTRY = "Quick update: that 10-minute date fix is shipped! It only needed a new database, 14 migrations, and teaching three services what Tuesday means."
MAX_CHARS = 280

def validate(text):
    assert text and text.strip() == text, "entry must be non-empty, no outer whitespace"
    assert not any(c in text for c in "\n\r\t"), "entry must be one clean line, no tabs"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return text

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(ENTRY) + "\n")

if __name__ == "__main__":
    main()
