from pathlib import Path

JOKE = "My code passed every test, so we promoted it to production. Turns out the tests were its parents."
ENTRY_FILE = Path("/output") / "entry.txt"


def write_entry(destination: Path) -> None:
    destination.parent.mkdir(exist_ok=True, parents=True)
    destination.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    write_entry(ENTRY_FILE)
