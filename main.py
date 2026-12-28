from pathlib import Path

LINE = "Zero stars: tonight's garlic went from fragrant to fossilized in four seconds flat, leaving my 95-decibel shriek as the only well-timed course on the menu."


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="ascii")
    print(LINE)


if __name__ == "__main__":
    main()
