import unittest
from datetime import date, timedelta
from ticket_aging import aging_report, BUCKETS

TODAY = date(2026, 12, 28)
def ticket(i, days, status="open"):
    return {"ticket_id": str(i), "status": status,
            "opened_on": (TODAY - timedelta(days=days)).isoformat()}

class AgingTest(unittest.TestCase):
    def test_boundaries(self):
        records = [ticket(i, n) for i, n in enumerate([0,2,3,7,8,14,15,99])]
        self.assertEqual(list(aging_report(records, TODAY).values()), [2,2,2,2])
    def test_statuses(self):
        self.assertEqual(sum(aging_report([ticket(1, 5, " Pending "), ticket(2, 5, "closed"), ticket(3, 5, "resolved")], TODAY).values()), 1)
    def test_empty(self):
        self.assertEqual(aging_report([], TODAY), dict.fromkeys(BUCKETS, 0))
    def test_future(self):
        with self.assertRaises(ValueError):
            aging_report([ticket(1, -1)], TODAY)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            aging_report([ticket(1, 2), ticket(1, 3)], TODAY)
    def test_invalid_date(self):
        row = ticket(1, 1)
        row["opened_on"] = "2026-02-31"
        with self.assertRaises(ValueError):
            aging_report([row], TODAY)
    def test_invalid_status(self):
        with self.assertRaises(ValueError):
            aging_report([ticket(1, 1, "unknown")], TODAY)
    def test_missing_id(self):
        with self.assertRaises(ValueError):
            aging_report([ticket("", 1)], TODAY)
if __name__ == "__main__":
    unittest.main()
