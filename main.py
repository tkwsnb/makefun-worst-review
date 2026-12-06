from pathlib import Path

SETUP = "This code works, which is the worst thing about it"
CONSEQUENCE = "because now nobody will ever let you rewrite it."
TEXT = ", ".join((SETUP, CONSEQUENCE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
