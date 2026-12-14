import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT = Path(__file__).resolve().parent


def run(csv_path):
    return subprocess.run(
        [sys.executable, str(PROJECT / "forecast.py"), str(csv_path)],
        capture_output=True,
        text=True,
    )


class ForecastTests(unittest.TestCase):
    def test_demo_backtest_and_next_day(self):
        result = run(PROJECT / "demo.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [
                "Holdout days: 7",
                "Same weekday last week MAE: 0.00",
                "Previous day baseline MAE: 6.86",
                "Next day forecast (same weekday last week): 30",
            ],
        )

    def test_missing_day_rejects_backtest(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "gap.csv"
            demo = (PROJECT / "demo.csv").read_text(encoding="utf-8")
            path.write_text(demo.replace("2026-01-10,8\n", ""), encoding="utf-8")
            result = run(path)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("dates must be consecutive and ascending", result.stderr)


if __name__ == "__main__":
    unittest.main()
