import unittest
from csv_column_stats import analyze, column_stats

class TestStats(unittest.TestCase):
    def test_numeric_column(self):
        s = column_stats(["10", "20", "", "30"])
        self.assertEqual(s["type"], "number")
        self.assertEqual((s["count"], s["missing"]), (3, 1))
        self.assertEqual((s["mean"], s["median"], s["min"], s["max"]), (20.0, 20.0, 10.0, 30.0))
    def test_grouped_thousands(self):
        s = column_stats(["1,234.5", "2,000"])
        self.assertEqual(s["max"], 2000.0)
    def test_text_column(self):
        s = column_stats(["red", "blue", "red", ""])
        self.assertEqual(s["type"], "text")
        self.assertEqual((s["distinct"], s["missing"]), (2, 1))
        self.assertEqual(s["top"][0], {"value": "red", "count": 2})
    def test_mixed_is_text(self):
        self.assertEqual(column_stats(["1", "two"])["type"], "text")
    def test_analyze(self):
        stats = analyze([{"a": "1", "b": "x"}, {"a": "3", "b": "y"}])
        self.assertEqual(stats["a"]["mean"], 2.0)
        self.assertEqual(analyze([]), {})

if __name__ == "__main__":
    unittest.main()
