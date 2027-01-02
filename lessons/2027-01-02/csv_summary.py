"""Summarize a CSV file containing a numeric 'score' column."""
import csv
from pathlib import Path
import sys


def summarize(path: Path) -> tuple[int, float]:
    values: list[float] = []
    with path.open(newline="", encoding="utf-8") as stream:
        for row_number, row in enumerate(csv.DictReader(stream), start=2):
            try:
                values.append(float(row["score"]))
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(f"invalid score on row {row_number}") from exc
    return len(values), (sum(values) / len(values) if values else 0.0)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python csv_summary.py FILE.csv")
    count, mean = summarize(Path(sys.argv[1]))
    print(f"rows={count}, mean={mean:.2f}")
