"""Offline reconciliation of software entitlements against assigned seats."""
import argparse
import csv
import io
import json
from pathlib import Path

DEMO_ENTITLEMENTS = """product,seats
Office Tools,3
Learning Suite,1
Graphics Tool,2
"""
DEMO_ASSIGNMENTS = """product,device
office tools,LAB-01
Office Tools,LAB-02
Office Tools,lab-01
Learning Suite,LAB-01
Learning Suite,LAB-03
Unknown Tool,LAB-02
"""

def normalize(value):
    """Match case-insensitively, ignoring leading/trailing spaces."""
    return value.strip().casefold()

def rows(stream, expected):
    reader = csv.DictReader(stream, strict=True)
    if reader.fieldnames != expected:
        raise ValueError("Expected CSV header: " + ",".join(expected))
    for row in reader:
        if None in row or any(row[k] is None or not row[k].strip() for k in expected):
            raise ValueError(f"Missing or extra value at line {reader.line_num}")
        yield reader.line_num, {k: row[k].strip() for k in expected}

def reconcile(entitlements, assignments):
    purchased = {}
    for line, row in rows(entitlements, ["product", "seats"]):
        key = normalize(row["product"])
        if key in purchased:
            raise ValueError(f"Duplicate entitlement product at line {line}")
        try:
            count = int(row["seats"])
        except ValueError:
            raise ValueError(f"Invalid seat count at line {line}") from None
        if count < 0:
            raise ValueError(f"Negative seat count at line {line}")
        purchased[key] = (row["product"], count)
    assigned = {}
    names = {}
    duplicates = []
    for line, row in rows(assignments, ["product", "device"]):
        key = normalize(row["product"])
        device = normalize(row["device"])
        names.setdefault(key, row["product"])
        devices = assigned.setdefault(key, set())
        if device in devices:
            duplicates.append({"line": line, "product": row["product"], "device": row["device"]})
        devices.add(device)
    report = []
    for key in sorted(purchased.keys() | assigned.keys()):
        name, available = purchased.get(key, (names.get(key, key), 0))
        used = len(assigned.get(key, set()))
        status = ("unlicensed" if key not in purchased else
                  "overallocated" if used > available else "within_entitlement")
        report.append({
            "product": name, "entitled": available, "assigned_unique": used,
            "surplus": max(available - used, 0), "shortfall": max(used - available, 0),
            "status": status
        })
    return {"products": report, "duplicates": duplicates,
            "totals": {
                "entitled": sum(r["entitled"] for r in report),
                "assigned_unique": sum(r["assigned_unique"] for r in report),
                "shortfall": sum(r["shortfall"] for r in report),
                "surplus": sum(r["surplus"] for r in report)
            }}

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Run with synthetic example data")
    parser.add_argument("--entitlements", type=Path)
    parser.add_argument("--assignments", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.demo:
            if args.entitlements or args.assignments:
                parser.error("--demo cannot be combined with CSV inputs")
            result = reconcile(io.StringIO(DEMO_ENTITLEMENTS), io.StringIO(DEMO_ASSIGNMENTS))
        else:
            if not args.entitlements or not args.assignments:
                parser.error("provide both CSV paths or --demo")
            with args.entitlements.open(encoding="utf-8-sig", newline="") as first, \
                 args.assignments.open(encoding="utf-8-sig", newline="") as second:
                result = reconcile(first, second)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Error: {error}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
