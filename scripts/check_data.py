"""Check the local input before starting Jupyter using the standard library."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/raw/football_player_rating_dataset.csv"


def main():
    with (ROOT / "docs/input-columns.csv").open(encoding="utf-8-sig", newline="") as file:
        expected = next(csv.reader(file))
    if not SOURCE.is_file():
        raise SystemExit(f"Place the source CSV at {SOURCE}")
    with SOURCE.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.reader(file, strict=True)
        header = next(rows, [])
        missing = sorted(set(expected) - set(header))
        if missing:
            raise SystemExit("Missing columns: " + ", ".join(missing))
        if len(header) != len(set(header)):
            raise SystemExit("Duplicate column names in the input CSV.")
        count = 0
        for count, row in enumerate(rows, start=1):
            if len(row) != len(header):
                raise SystemExit(f"Unexpected field count near line {rows.line_num}.")
        if not count:
            raise SystemExit("The CSV has no data rows.")
    print(f"Found all {len(expected)} required columns and {count:,} data rows.")


if __name__ == "__main__":
    main()
