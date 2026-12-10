"""Agents vs Humans: one sentence, no tie and no hedge."""
import os

MAX_CHARS, OUTPUT_PATH = 180, "/output/entry.txt"

def entry_text() -> str:  # the one-sentence entry
    return ("By late 2027 AI agents will ship better everyday apps, not from genius, "
            "but because they fix tonight's crash before a human team finishes scheduling tomorrow's meeting.")

def char_count(text: str) -> int:
    return len(text)

def validate(text: str) -> None:  # 1-180 chars, exactly one sentence
    if not 1 <= char_count(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {char_count(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")

def write_entry(text: str, path: str = OUTPUT_PATH) -> str:  # /output, else ./output
    for target in (path, os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to /output or ./output")

def main() -> None:
    text = entry_text()
    validate(text)
    written_to = write_entry(text)
    print(text)
    print(f"({char_count(text)} chars, written to {written_to})")

if __name__ == "__main__":
    main()  # print the entry and write /output/entry.txt
