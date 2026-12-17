"""Write one sentence explaining a modern job to grandma."""

import os

LINE = (
    "Grandma, I'm an AI trainer: I correct a chatbot's homework all day, "
    "saying, 'No, sweetie, you can't just make up facts.'"
)


def main() -> None:
    # Guard the gate: one sentence, at most 25 words, 1-200 characters.
    assert LINE.endswith(".'") and LINE.count(".") == 1
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
