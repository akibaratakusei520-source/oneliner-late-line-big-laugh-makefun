"""The Punchline That Arrived Late — a one-line entry for make.fun.

The funniest excuse for being late to work: the bed would not let go,
and it brought a lawyer.
"""

import os
from pathlib import Path

LINE = "My bed filed for custody of me this morning, and the hearing ran long — the judge ruled in its favour, obviously."

# The sealed gate accepts 1 to 140 characters of UTF-8 text; the line
# above is kept well inside that bound on purpose.
MAX_CHARS = 140

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"LINE must be at most {MAX_CHARS} characters")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
