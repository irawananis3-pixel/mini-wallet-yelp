import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆: Rent is three days late, but she tips the bubble-tea app like "
    "it raised her. I'm leather, not a suggestion box — yet I'm stuffed "
    "with receipts, expired loyalty cards, and exactly no cash."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
