"""A 5 a.m. alarm clock text-off line."""

LINE = (
    "Rise and shine: it's 5 a.m., and your past self clearly had a "
    "vendetta against your current self."
)


def validate(line: str) -> str:
    """Enforce the bounty gate: one line, 1-140 chars, ending in a period."""
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line.endswith("."), "line must end with a period"
    assert line == line.strip(), "line must not have surrounding whitespace"
    return line


def main() -> None:
    line = validate(LINE)
    print(line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
