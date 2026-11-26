"""Write the haunted server room door sign to /output/entry.txt (stdlib only)."""
import os

LINE = "PLEASE DO NOT FEED THE GHOST IN RACK 4. IT ALREADY KNOWS YOUR PASSWORD AND YOUR MOTHER'S MAIDEN NAME."
MAX_CHARS = 120


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, must be 1..{MAX_CHARS}"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be a single line with no surrounding whitespace"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
