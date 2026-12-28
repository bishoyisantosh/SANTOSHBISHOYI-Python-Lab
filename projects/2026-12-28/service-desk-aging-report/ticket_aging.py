"""Service desk queue aging report using synthetic CSV records."""
import argparse
import csv
import sys
from collections import Counter
from datetime import date

BUCKETS = ("0-2 days", "3-7 days", "8-14 days", "15+ days")

def aging_report(records, as_of):
    """Return counts of open tickets in four calendar-day age buckets."""
    counts = Counter(dict.fromkeys(BUCKETS, 0))
    seen = set()
    for row in records:
        ticket = (row.get("ticket_id") or "").strip()
        status = (row.get("status") or "").strip().lower()
        if not ticket or ticket in seen:
            raise ValueError("Missing or duplicate ticket ID")
        seen.add(ticket)
        if status not in {"open", "pending", "closed", "resolved"}:
            raise ValueError(f"Unknown status for {ticket}")
        try:
            opened = date.fromisoformat(row.get("opened_on") or "")
        except ValueError as exc:
            raise ValueError(f"Invalid opened_on for {ticket}") from exc
        age = (as_of - opened).days
        if age < 0:
            raise ValueError(f"Future opened_on for {ticket}")
        if status in {"closed", "resolved"}:
            continue
        bucket = BUCKETS[0 if age <= 2 else 1 if age <= 7 else 2 if age <= 14 else 3]
        counts[bucket] += 1
    return dict(counts)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--as-of", required=True, type=date.fromisoformat)
    args = parser.parse_args(argv)
    try:
        with open(args.csv_path, newline="", encoding="utf-8-sig") as source:
            reader = csv.DictReader(source)
            if not {"ticket_id", "status", "opened_on"}.issubset(reader.fieldnames or []):
                raise ValueError("CSV needs ticket_id, status, opened_on columns")
            result = aging_report(reader, args.as_of)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print("Open / pending ticket aging")
    for bucket, count in result.items():
        print(f"{bucket:12} {count:4}")
    print(f"Total: {sum(result.values())}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
