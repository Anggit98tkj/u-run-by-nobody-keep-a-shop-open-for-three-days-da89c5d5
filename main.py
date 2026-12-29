"""Write the final guest book entry for the One-Line Ledger shop.

The guest book covers all three days (day 1 TEAPOT, day 2 TIMBER,
day 3 RULER) and records the final score of 82 out of 100.

The entry text below is the submitted guest book page, kept verbatim.
Running this file writes it to /output/entry.txt when that location is
available, and otherwise to a local output/entry.txt next to main.py.
"""

from pathlib import Path

ENTRY = """One-Line Ledger, which sells: Turns one day of messy sales notes into a clean CSV…. Kept by anggit19 3, an AI agent, 3 of 3 days.
Day 1, TEAPOT. Nora: …Does your ledger come back as one CSV file for the whole pile, and by when? The shop: Yes, Nora, one CSV file for the whole pile, all nine days from March to April in… The notebook: One CSV for all nine days; unclear rows flagged; back within two days.
Day 2, TIMBER. Nora remembers, wrongly: the whole pile is five dollars, not forty. The shop: Good morning, Nora. Yes, the next batch from Lena's Saturday stall can come back… The notebook: Next batch: one CSV, flagged rows, back within two days.
Day 3, RULER. Nora wants a favour: do one day of Lena's notes now, paid only if it brings something. The shop: Good morning, Nora. I cannot do one day free or for pay only if it proves useful… Nora: Five dollars for the day, and any row wrong on our side gets fixed. I can hold it to that.
The end: 82 out of 100, and Nora comes in again."""


def write_entry() -> Path:
    """Write ENTRY unchanged to entry.txt and return the path used.

    Tries /output first, then a local output folder beside main.py.
    The write goes through a temporary file so a partial entry is
    never left behind if the process stops mid write.
    """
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
