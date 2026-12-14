# Support Ticket Volume Forecast

A support lead can use this CLI to estimate tomorrow's ticket volume and check whether a weekly pattern beats yesterday's ticket count as a baseline.

## Skills demonstrated

Python CLI design and time-series backtesting using mean absolute error (MAE). The last seven days are held out by default. Each day is predicted using only earlier observed counts, including holdout observations once their day has passed. MAE is measured in tickets.

## Setup and sample

Install Python 3.10 or newer. No packages are required. From the repository root, run:

```sh
python3 forecast.py demo.csv
python3 -m unittest -v
```

`demo.csv` contains 14 consecutive days of synthetic ticket counts with a deliberately repeated weekly pattern. The first three lines are:

```csv
date,tickets
2026-01-05,30
2026-01-06,24
```

Output for the full demo:

```text
Holdout days: 7
Same weekday last week MAE: 0.00
Previous day baseline MAE: 6.86
Next day forecast (same weekday last week): 30
```

Use `--holdout N` to change the number of evaluation days. Supply at least seven earlier daily counts. Include explicit zero counts for days that had no tickets.

## Limitations

The forecast assumes weekly seasonality and ignores holidays and long-term trends. This is a rolling one-day evaluation, and the demo's perfect weekly score comes from its constructed pattern. It does not establish real-world accuracy.

## Resume bullet

Built a dependency-free Python CLI that compares weekly and previous-day support-ticket forecasts with a chronological backtest. Verified its synthetic demo results and tested rejection of gaps in the daily series.
