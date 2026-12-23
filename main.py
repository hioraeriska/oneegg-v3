import os
from pathlib import Path

LINE = (
    "Fry 15g finely grated Parmesan 60 seconds until lacy, crack one egg "
    "on top, lid 45 seconds: crisp cheese skirt, jammy yolk; if it "
    "browns fast, drop heat to low."
)


def validate(line):
    # Brief: plain text, under 180 chars, one egg, one addition.
    assert 1 <= len(line) < 180, len(line)
    assert "one egg" in line and "Parmesan" in line
    assert "\n" not in line and "http" not in line and "#" not in line


def main():
    validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
