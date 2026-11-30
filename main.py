from pathlib import Path

joke = "My code passed every test, so we promoted it to production. Turns out the tests were its parents."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(joke, encoding="utf-8")
