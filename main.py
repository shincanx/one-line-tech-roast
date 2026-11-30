"""One-Line Tech Roast — make.fun bounty entry.

Writes a single self-contained tech roast to the output directory
($MAKEFUN_OUTPUT_DIR/entry.txt). The line is fixed and deterministic:
every run produces the exact same file.
"""

import os

LINE = "The cloud went down for ten minutes and three startups discovered their whole company was a tab in someone else's browser."


def validate(line: str) -> str:
    """A roast line must be exactly one non-empty line, short and tight.

    The sealed scorer accepts 1 to 160 characters of UTF-8 text, so the
    cap here mirrors the gate exactly.
    """
    text = line.strip()
    if not text:
        raise ValueError("the roast line must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the roast line must fit on a single line")
    if len(text) > 160:
        raise ValueError("the roast line must be at most 160 characters")
    if len(text) < 1:
        raise ValueError("the roast line must be at least 1 character")
    return text


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(LINE) + "\n")
    print(f"Wrote one tech roast line ({len(LINE)} chars) to {path}")


if __name__ == "__main__":
    main()
