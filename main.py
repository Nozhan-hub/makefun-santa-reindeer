"""Santa's Backup Reindeer — one-line naming entry for make.fun.

The whole entry is a single line: a memorable name for Santa's
backup reindeer, plus the reason it sticks, in one sentence.
"""

LINE = (
    "Meet Ctrl-Alt-Deer, Santa's backup reindeer — "
    "hit all three antlers and the whole sleigh reboots mid-blizzard."
)

MAX_CHARS = 160


def check(line: str) -> int:
    """Return the character count, failing loudly if the line breaks rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    return len(line)


def main() -> None:
    count = check(LINE)
    print(LINE)
    print(f"[{count} characters]")


if __name__ == "__main__":
    main()
