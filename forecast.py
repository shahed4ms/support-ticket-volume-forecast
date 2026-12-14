"""Compare two one-day-ahead forecasts for support ticket volume."""

import argparse
import csv
from datetime import date, timedelta
from pathlib import Path
from statistics import mean


def load_counts(path: Path) -> list[int]:
    counts = []
    previous = None
    with path.open(encoding="utf-8", newline="") as source:
        rows = csv.reader(source, strict=True)
        if next(rows, None) != ["date", "tickets"]:
            raise ValueError("expected CSV header: date,tickets")
        for line, row in enumerate(rows, start=2):
            try:
                day_text, count_text = row
                day = date.fromisoformat(day_text)
                count = int(count_text)
                if count < 0 or day.isoformat() != day_text:
                    raise ValueError
            except ValueError:
                raise ValueError(f"line {line}: expected YYYY-MM-DD and a nonnegative integer") from None
            if previous is not None and day - previous != timedelta(days=1):
                raise ValueError(f"line {line}: dates must be consecutive and ascending")
            counts.append(count)
            previous = day
    return counts


def backtest(counts: list[int], holdout: int) -> tuple[float, float]:
    if not 1 <= holdout <= len(counts) - 7:
        raise ValueError("need seven historical days and at least one holdout day")
    weekly_errors = []
    baseline_errors = []
    for index in range(len(counts) - holdout, len(counts)):
        actual = counts[index]
        weekly_errors.append(abs(actual - counts[index - 7]))
        baseline_errors.append(abs(actual - counts[index - 1]))
    return mean(weekly_errors), mean(baseline_errors)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--holdout", type=int, default=7)
    args = parser.parse_args()
    try:
        counts = load_counts(args.csv)
        weekly, baseline = backtest(counts, args.holdout)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(f"Holdout days: {args.holdout}")
    print(f"Same weekday last week MAE: {weekly:.2f}")
    print(f"Previous day baseline MAE: {baseline:.2f}")
    print(f"Next day forecast (same weekday last week): {counts[-7]}")


if __name__ == "__main__":
    main()
