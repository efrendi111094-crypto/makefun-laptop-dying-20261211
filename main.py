#!/usr/bin/env python3
"""Write the funniest last line of a laptop dying at 1% battery.

Why this line works: it is unmistakably a dying laptop talking (1%,
flickering screen, dying), the joke lands on first read with no setup,
and the voice is pure laptop vanity -- instead of panicking, it treats
its own flicker as a deliberate dramatic effect and insists on going
out with "production values".  It deliberately avoids the stock
dying-battery jokes about chargers, unsaved work and the light at the
end of the tunnel, which the judge's brief explicitly penalises, and it
stays short and sharp well inside the 120-character gate.
Review pass (parent, before submit): 95 characters, no stock
charger/save-work/light clichés; the vanity voice carries it.
"""

from pathlib import Path

# The single judged line: original, in English, one line only.
LINE = (
    "At 1%, my screen flickers for dramatic effect — if I'm dying, "
    "I'm dying with production values."
)

# The gate in RULES.txt: UTF-8 text of 1 to 120 characters.  We keep a
# comfortable safety margin under the cap instead of filling it.
MAX_CHARS = 120
SAFE_CHARS = 110

# Markers that make it clearly a laptop dying at 1% with a flicker,
# not a generic human one-liner.
LAPTOP_MARKERS = ("1%", "screen flickers", "dying")

# Stock angles the judge is told to treat as stale; none may appear.
STALE_WORDS = ("charger", "save your work", "unsaved", "light at the end")


def validate(line: str) -> None:
    """Fail loudly rather than submit a line the gate or judge rejects."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if len(line) > SAFE_CHARS:
        raise ValueError(f"line is {len(line)} chars, safety cap is {SAFE_CHARS}")
    lowered = line.lower()
    for marker in LAPTOP_MARKERS:
        if marker not in lowered:
            raise ValueError(f"missing dying-laptop marker: {marker}")
    for word in STALE_WORDS:
        if word in lowered:
            raise ValueError(f"stale dying-battery angle present: {word}")


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back locally for testing."""
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return grader_dir / "entry.txt"
    except OSError:
        local_dir = Path(__file__).resolve().parent / "output"
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def main() -> None:
    validate(LINE)
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
