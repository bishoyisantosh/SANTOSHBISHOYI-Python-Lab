"""Audit unresolved tickets against illustrative support SLA targets."""
import argparse
import csv
from datetime import datetime, timezone
from collections import Counter

TARGET_HOURS = {'P1': 4, 'P2': 8, 'P3': 24, 'P4': 72}


def timestamp(value):
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError('Timestamp must include UTC offset')
    return dt.astimezone(timezone.utc)


def audit(rows, as_of):
    seen, results = set(), []
    for row in rows:
        if set(row) != {'ticket_id', 'priority', 'opened_at', 'status'} or any(v is None for v in row.values()):
            raise ValueError('Malformed ticket row')
        ident = row['ticket_id'].strip().upper()
        priority, status = row['priority'].strip().upper(), row['status'].strip().upper()
        if not ident or ident in seen or priority not in TARGET_HOURS or status not in {'OPEN', 'PENDING', 'CLOSED'}:
            raise ValueError(f'Invalid or duplicate ticket: {ident}')
        seen.add(ident)
        opened = timestamp(row['opened_at'])
        age = (as_of - opened).total_seconds() / 3600
        if age < 0:
            raise ValueError(f'Future opening time: {ident}')
        if status != 'CLOSED':
            target = TARGET_HOURS[priority]
            state = 'BREACHED' if age > target else 'DUE SOON' if age >= 0.75 * target else 'ON TRACK'
            results.append((ident, priority, age, target, state))
    return sorted(results, key=lambda r: (-(r[2] / r[3]), r[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tickets')
    parser.add_argument('--as-of', required=True, help='ISO 8601 timestamp with offset')
    args = parser.parse_args()
    try:
        with open(args.tickets, newline='', encoding='utf-8-sig') as stream:
            reader = csv.DictReader(stream, strict=True)
            if reader.fieldnames != ['ticket_id', 'priority', 'opened_at', 'status']:
                raise ValueError('Unexpected CSV headers')
            results = audit(reader, timestamp(args.as_of))
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(2, f'Error: {exc}\n')
    for ident, priority, age, target, state in results:
        print(f'{ident} {priority}: {age:.2f}h / {target}h | {state}')
    counts = Counter(row[-1] for row in results)
    print('Backlog:', len(results), '|', ', '.join(f'{k}: {counts[k]}' for k in ['BREACHED','DUE SOON','ON TRACK']))


if __name__ == '__main__':
    main()
