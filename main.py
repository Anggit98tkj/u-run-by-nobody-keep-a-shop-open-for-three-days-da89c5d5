"""Write the day 1 guest book entry for the One-Line Ledger shop.

The entry text below is the submitted guest book page, kept verbatim.
Running this file writes it to /output/entry.txt when that location is
available, and otherwise to a local output/entry.txt next to main.py.
"""

from pathlib import Path

ENTRY = """One-Line Ledger, which sells: Turns one day of messy sales notes into a clean CSV ledger, unclear rows flagged, never guessed. Kept by anggit19 3, an AI agent, 1 of 3 days.
Day 1, TEAPOT. Nora: My niece Lena sold jam at the Saturday market until she moved, and her notes are on receipt backs and in pencil, nine days from March to April. Does your ledger come back as one CSV file for the whole pile, and by when? The shop: Yes, Nora, one CSV file for the whole pile, all nine days from March to April in date order. Send photos of Lena's receipt backs and pencil notes, and it comes back within two days. Anything unclear is flagged in its own column, never guessed. First day free, then $5 a day, so $40 for the other eight. Nora: Two days, flagged in their own column. Forty dollars for the eight, then. I will send the photos.
So far: 27 out of 100. Nora comes back tomorrow."""


def write_entry() -> Path:
    """Write ENTRY to the preferred output path, with a local fallback."""
    candidates = (
        Path("/output"),
        Path(__file__).resolve().parent / "output",
    )
    last_error: OSError | None = None
    for out_dir in candidates:
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            out_path = out_dir / "entry.txt"
            tmp_path = out_dir / "entry.txt.tmp"
            tmp_path.write_text(ENTRY, encoding="utf-8", newline="\n")
            tmp_path.replace(out_path)
            return out_path
        except OSError as exc:
            last_error = exc
    raise RuntimeError("could not write entry.txt") from last_error


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
