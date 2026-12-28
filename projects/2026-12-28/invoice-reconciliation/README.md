# Invoice reconciliation

Learning project for finance and MIS: match invoice totals with partial payments and highlight open, overpaid and unmatched records. Amounts use Decimal, not binary floats. IDs are case-insensitive. All CSV rows are synthetic; duplicate billed IDs and malformed rows fail explicitly. No tax, accounting posting or banking integration.

## Run (Python 3.10+)

```sh
python reconcile.py invoices.csv payments.csv
python -m unittest -v
```

The demonstration contains one paid, one open, one overpaid and one unmatched invoice ID. Positive balances are outstanding; negative balances indicate overpayment or unmatched payment.
