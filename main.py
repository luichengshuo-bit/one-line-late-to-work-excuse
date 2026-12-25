"""Write the one-line late-to-work excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "Sorry I'm late—the elevator stopped at every floor to remind me who I'll never promote."


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        write_entry(target)
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
