"""Produce a row-level data quality report for a synthetic asset register."""
import argparse
import csv
import json
import re
from collections import Counter

COLUMNS = ['asset_id', 'serial', 'category', 'status', 'location']
CATEGORIES = {'LAPTOP', 'DESKTOP', 'PRINTER', 'NETWORK'}
STATUSES = {'ACTIVE', 'SPARE', 'REPAIR', 'RETIRED'}


def check(rows):
    normalized = []
    for raw in rows:
        if set(raw) != set(COLUMNS) or any(v is None for v in raw.values()):
            raise ValueError('Malformed CSV row')
        normalized.append({key: raw[key].strip().upper() for key in COLUMNS})
    ids = Counter(row['asset_id'] for row in normalized if row['asset_id'])
    serials = Counter(row['serial'] for row in normalized if row['serial'])
    issues = []
    for number, row in enumerate(normalized, 1):
        findings = []
        if not re.fullmatch(r'AST-\d{4}', row['asset_id']):
            findings.append('invalid asset ID')
        if ids[row['asset_id']] > 1:
            findings.append('duplicate asset ID')
        if not row['serial']:
            findings.append('missing serial')
        elif serials[row['serial']] > 1:
            findings.append('duplicate serial')
        if row['category'] not in CATEGORIES:
            findings.append('unknown category')
        if row['status'] not in STATUSES:
            findings.append('unknown status')
        if row['status'] != 'RETIRED' and not row['location']:
            findings.append('missing location')
        if findings:
            issues.append({'record': number, 'asset_id': row['asset_id'], 'issues': findings})
    return {'records': len(normalized), 'valid': len(normalized) - len(issues), 'flagged': issues}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('assets')
    args = parser.parse_args()
    try:
        with open(args.assets, newline='', encoding='utf-8-sig') as stream:
            reader = csv.DictReader(stream, strict=True)
            if reader.fieldnames != COLUMNS:
                raise ValueError('Unexpected CSV headers')
            report = check(reader)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f'Error: {exc}\n')
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
