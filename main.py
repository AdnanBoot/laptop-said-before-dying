from pathlib import Path

LINE = "You cooked my CPU on a duvet for 87 Chrome tabs; my 1% battery says enjoy rewriting that thesis from memory."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
