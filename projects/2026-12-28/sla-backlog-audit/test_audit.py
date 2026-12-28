import unittest
from audit import audit, timestamp

NOW = timestamp('2026-12-28T12:00:00Z')


def ticket(ident='A', priority='P1', opened='2026-12-28T08:00:00Z', status='OPEN'):
    return dict(ticket_id=ident, priority=priority, opened_at=opened, status=status)


class AuditTests(unittest.TestCase):
    def test_threshold_and_order(self):
        rows = [ticket('B', opened='2026-12-28T06:00:00Z'), ticket('A'),
                ticket('C', opened='2026-12-28T11:00:00Z')]
        self.assertEqual([(r[0], r[-1]) for r in audit(rows, NOW)],
                         [('B', 'BREACHED'), ('A', 'DUE SOON'), ('C', 'ON TRACK')])

    def test_closed_empty_offset(self):
        self.assertEqual(audit([ticket(status='CLOSED')], NOW), [])
        self.assertEqual(audit([], NOW), [])
        self.assertEqual(timestamp('2026-12-28T17:30:00+05:30'), NOW)

    def test_invalid_values(self):
        for row in [ticket(priority='P0'), ticket(ident=''), ticket(status='ACTIVE'),
                    ticket(opened='2026-12-28T13:00:00Z'), ticket(opened='2026-12-28T08:00:00')]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                audit([row], NOW)
        with self.assertRaises(ValueError):
            audit([ticket(), ticket()], NOW)
