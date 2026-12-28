# Software License Seat Reconciliation

A small offline Python 3 command-line project for IT support and inventory/MIS practice. Reconcile a CSV of purchased software seats with a CSV of assigned device seats. Reports overallocated and unknown products, unused seats, unique assignments, duplicate rows, and totals. No packages, external API, internet access or paid services required.

## Try the synthetic data

```sh
python license_reconcile.py --demo
python -m unittest -v test_license_reconcile.py
```

Expected totals in the demo: 6 entitled seats, 5 unique assignments, 2 shortfall, 3 surplus. One duplicate assignment is identified. Surplus in one product cannot offset a shortfall in another.

## Use your own CSVs locally

Entitlements CSV (exact headers):
```csv
product,seats
Office Tools,3
Learning Suite,1
```
Assignments CSV:
```csv
product,device
Office Tools,LAB-01
Learning Suite,LAB-03
```

```sh
python license_reconcile.py --entitlements entitlements.csv --assignments assignments.csv
```

Output is JSON on stdout. Invalid headers, missing/extra fields, repeated entitlement products, and invalid/negative seat counts are rejected with an informative message and exit code 2. Names and device IDs are matched case-insensitively after trimming spaces. Each distinct device counts once per product; repeated assignment rows are flagged.

This educational tool assumes device-based seats and stable identifiers. It does not discover installations, check a vendor's license agreement, enforce license compliance, or handle user/concurrent/subscription-specific licensing. Use only synthetic data in public repositories; real device inventories should remain private.
