import os

AWAY_LINE = (
    "Away until Monday — 3% battery, no signal. Urgent? Ask the desk "
    "kettle; it knows as much as I do, and it boils faster."
)


def emit() -> None:
    # One short away line, written deterministically.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(AWAY_LINE.strip())


if __name__ == "__main__":
    emit()
