import unittest
from check_assets import check


def row(asset='AST-0001', serial='SYN-1', category='LAPTOP', status='ACTIVE', location='LAB'):
    return dict(asset_id=asset, serial=serial, category=category, status=status, location=location)


class QualityTests(unittest.TestCase):
    def test_clean_and_empty(self):
        self.assertEqual(check([row(asset=' ast-0001 '), row('AST-0002','SYN-2',status='RETIRED',location='')])['valid'], 2)
        self.assertEqual(check([]), {'records': 0, 'valid': 0, 'flagged': []})

    def test_duplicate_both_records(self):
        report = check([row(), row('ast-0001', 'syn-1')])
        self.assertEqual(report['valid'], 0)
        self.assertEqual([r['issues'] for r in report['flagged']], [['duplicate asset ID','duplicate serial']]*2)

    def test_multiple_errors_and_bad_shape(self):
        findings = check([row('INVALID', '', 'TABLET', 'LOST', '')])['flagged'][0]['issues']
        self.assertEqual(len(findings), 5)
        with self.assertRaises(ValueError):
            check([{'asset_id': 'A'}])
