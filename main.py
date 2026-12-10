from pathlib import Path

LINE = (
    "You call me low-maintenance, which is kind; I call it three dry Tuesdays, "
    "two curled leaves, and a memory longer than your intentions."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
