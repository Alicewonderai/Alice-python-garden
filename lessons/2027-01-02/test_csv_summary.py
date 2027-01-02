import tempfile
import unittest
from pathlib import Path

from csv_summary import summarize


class CsvSummaryTests(unittest.TestCase):
    def test_mean_and_count(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "scores.csv"
            path.write_text("name,score\nAda,80\nLin,100\n", encoding="utf-8")
            self.assertEqual(summarize(path), (2, 90.0))

    def test_empty_file_has_zero_mean(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "scores.csv"
            path.write_text("name,score\n", encoding="utf-8")
            self.assertEqual(summarize(path), (0, 0.0))


if __name__ == "__main__":
    unittest.main()
