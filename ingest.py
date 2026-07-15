from pathlib import Path

INPUT_FILE = "vocabulary.txt"
OUTPUT_FILE = "quizlet_import.txt"

text = Path(INPUT_FILE).read_text(encoding="utf-8").strip()

cards = []

for block in text.split("\n\n"):
    lines = [l.strip() for l in block.splitlines() if l.strip()]
    if len(lines) < 2:
        continue

    term = lines[0]
    definition = " ".join(lines[1:])

    cards.append(f"{term}\t{definition}")

Path(OUTPUT_FILE).write_text("\n".join(cards), encoding="utf-8")

print(f"Done! Converted {len(cards)} cards.")