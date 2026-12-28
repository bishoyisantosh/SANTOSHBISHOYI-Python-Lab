import io
import unittest
from contextlib import redirect_stdout, redirect_stderr
import json
from license_reconcile import reconcile, main, DEMO_ENTITLEMENTS, DEMO_ASSIGNMENTS

def run(entitlements, assignments):
    return reconcile(io.StringIO(entitlements), io.StringIO(assignments))

E = "product,seats\n"
A = "product,device\n"

class ReconciliationTests(unittest.TestCase):
    def test_demo_totals(self):
        r = run(DEMO_ENTITLEMENTS, DEMO_ASSIGNMENTS)
        self.assertEqual(r["totals"], dict(entitled=6,assigned_unique=5,shortfall=2,surplus=3))
        self.assertEqual(len(r["duplicates"]), 1)
    def test_case_insensitive_unique_assignment(self):
        r = run(E+"Tool,5\n", A+" TOOL ,PC1\ntool, pc1 \n")
        self.assertEqual(r["products"][0]["assigned_unique"], 1)
        self.assertEqual(r["duplicates"][0]["line"], 3)
    def test_unknown_product(self):
        self.assertEqual(run(E, A+"Mystery,X\n")["products"][0]["status"],"unlicensed")
    def test_overallocation(self):
        r = run(E+"Tool,0\n", A+"Tool,X\n")["products"][0]
        self.assertEqual((r["status"],r["shortfall"]),("overallocated",1))
    def test_unused_entitlement(self):
        self.assertEqual(run(E+"Tool,3\n", A)["products"][0]["surplus"],3)
    def test_distinct_products_same_device(self):
        self.assertEqual(run(E+"A,1\nB,1\n", A+"A,X\nB,X\n")["totals"]["assigned_unique"],2)
    def test_duplicate_entitlement(self):
        with self.assertRaisesRegex(ValueError,"Duplicate entitlement"):
            run(E+"tool,1\nTOOL,2\n", A)
    def test_negative_seats(self):
        with self.assertRaisesRegex(ValueError,"Negative seat"):
            run(E+"Tool,-1\n", A)
    def test_noninteger_seats(self):
        with self.assertRaisesRegex(ValueError,"Invalid seat"):
            run(E+"Tool,1.5\n", A)
    def test_headers(self):
        with self.assertRaisesRegex(ValueError,"Expected CSV header"):
            run("bad,header\n", A)
    def test_missing_value(self):
        with self.assertRaisesRegex(ValueError,"Missing or extra"):
            run(E+"Tool,1\n", A+"Tool,\n")
    def test_extra_value(self):
        with self.assertRaisesRegex(ValueError,"Missing or extra"):
            run(E+"Tool,1,extra\n", A)
    def test_empty(self):
        self.assertEqual(run(E,A)["totals"],dict(entitled=0,assigned_unique=0,shortfall=0,surplus=0))
    def test_quoted_product(self):
        r = run(E+'"Tools, Inc.",1\n', A+'"Tools, Inc.",PC1\n')
        self.assertEqual(r["products"][0]["status"],"within_entitlement")
    def test_invalid_cli(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            main([])
        self.assertEqual(error.exception.code,2)
    def test_demo_cli(self):
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(["--demo"]),0)
        self.assertEqual(json.loads(out.getvalue())["totals"]["shortfall"],2)
if __name__ == "__main__":
    unittest.main()
