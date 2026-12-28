import tempfile
import unittest
from decimal import Decimal as D
from pathlib import Path
from reconcile import amount, read_records, reconcile


class ReconciliationTests(unittest.TestCase):
    def test_split_payments_and_open(self):
        rows = reconcile([('A', D('10')), ('B', D('5'))],
                         [('A', D('4')), ('A', D('6')), ('B', D('1'))])
        self.assertEqual(rows[0], ('A', D(10), D(10), D(0), 'PAID'))
        self.assertEqual(rows[1][-2:], (D(4), 'OPEN'))

    def test_overpaid_orphan_and_empty(self):
        rows = reconcile([('A', D(1))], [('A', D(2)), ('Z', D(3))])
        self.assertEqual([r[-1] for r in rows], ['OVERPAID', 'UNMATCHED'])
        self.assertEqual(reconcile([], []), [])

    def test_bad_amounts_and_duplicate(self):
        for raw in ['abc', 'NaN', 'Infinity', '-1', '0.001', '1000000000']:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                amount(raw)
        with self.assertRaises(ValueError):
            reconcile([('A', D(1)), ('A', D(2))], [])

    def test_csv_normalization_and_malformed(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sample.csv'
            path.write_text('invoice_id,amount\n a ,0.10\n')
            self.assertEqual(list(read_records(path, 'invoice_id', 'amount')), [('A', D('.10'))])
            path.write_text('invoice_id,amount\nA,2,extra\n')
            with self.assertRaises(ValueError):
                list(read_records(path, 'invoice_id', 'amount'))
