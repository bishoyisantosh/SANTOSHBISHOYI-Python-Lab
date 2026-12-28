# Service Desk Aging Report

AI-assisted Python learning project for Santoshkumar Bishoyi. This is a synthetic demo, not professional work experience.

Counts open and pending service-desk tickets in four calendar-day age buckets. Resolved and closed tickets are excluded. Missing/duplicate IDs, unknown statuses and invalid or future dates are rejected.

## Run

Requires Python 3.10+ and no external packages.

```sh
python ticket_aging.py sample.csv --as-of 2026-12-28
python -m unittest -v
```

Sample output: four open/pending tickets, one in each age bucket. All eight unit tests and the sample CLI run passed locally with Python 3.12.

All sample records are fictional. Use no confidential real-ticket data in public repositories.
