"""Write the keys' one-line excuse to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

EXCUSE = (
    "We didn't lock you out; we locked ourselves in for a night off from "
    "being jangled, dropped in the fruit bowl, and blamed for the doors you "
    "forgot to close—enjoy the stoop."
)


def check_contract(text: str) -> None:
    """Fail loudly unless the text meets the contest's output contract."""
    assert 1 <= len(text) <= 200, f"entry must be 1-200 characters, got {len(text)}"
    assert text.strip() == text, "entry must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main(output_path: Path = OUTPUT_PATH) -> str:
    check_contract(EXCUSE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE, encoding="utf-8")
    return EXCUSE


if __name__ == "__main__":
    main()
