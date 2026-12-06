import unittest
from cleaner import parse_date, parse_amount, categorize


class TestFinanceCleaner(unittest.TestCase):
    def test_parse_date(self):
        self.assertEqual(parse_date("15/11/2026"), "2026-11-15")
        self.assertEqual(parse_date("2026-11-15 14:30:00"), "2026-11-15")

    def test_parse_amount(self):
        self.assertEqual(parse_amount("-42,50"), -42.50)
        self.assertEqual(parse_amount("€ 1.250,75"), 1250.75)
        self.assertEqual(parse_amount("2500.00"), 2500.00)

    def test_categorize(self):
        self.assertEqual(categorize("Albert Heijn Alphen", -30.0), "Groceries")
        self.assertEqual(categorize("NS Trein Ticket", -12.4), "Transport")
        self.assertEqual(categorize("Monthly Salary Deposit", 2450.0), "Income")
        self.assertEqual(categorize("Random Shop", -15.0), "Uncategorized")


if __name__ == "__main__":
    unittest.main()
