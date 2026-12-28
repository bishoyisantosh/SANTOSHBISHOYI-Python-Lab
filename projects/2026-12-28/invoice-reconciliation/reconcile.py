"""Match invoice and payment records by invoice ID using exact decimal amounts."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


def amount(text):
    try:
        value = Decimal(text)
        if not value.is_finite() or value < 0 or value > Decimal('999999999.99') or value.as_tuple().exponent < -2:
            raise ValueError
        return value
    except (InvalidOperation, ValueError):
        raise ValueError(f'Invalid monetary amount: {text!r}') from None


def read_records(path, key, value):
    with open(path, newline='', encoding='utf-8-sig') as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != [key, value]:
            raise ValueError(f'Expected CSV columns {key},{value}')
        for line, row in enumerate(reader, 2):
            if None in row or any(v is None for v in row.values()) or not row[key].strip():
                raise ValueError(f'Malformed record at line {line}')
            yield row[key].strip().upper(), amount(row[value])


def reconcile(invoices, payments):
    billed = {}
    for identifier, value in invoices:
        if identifier in billed:
            raise ValueError(f'Duplicate invoice: {identifier}')
        billed[identifier] = value
    paid = {}
    for identifier, value in payments:
        paid[identifier] = paid.get(identifier, Decimal(0)) + value
    report = []
    for identifier in sorted(billed.keys() | paid.keys()):
        bill, payment = billed.get(identifier, Decimal(0)), paid.get(identifier, Decimal(0))
        balance = bill - payment
        status = ('UNMATCHED' if identifier not in billed else
                  'PAID' if balance == 0 else 'OVERPAID' if balance < 0 else 'OPEN')
        report.append((identifier, bill, payment, balance, status))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('invoices', type=Path)
    parser.add_argument('payments', type=Path)
    args = parser.parse_args()
    try:
        rows = reconcile(read_records(args.invoices, 'invoice_id', 'amount'),
                         read_records(args.payments, 'invoice_id', 'amount'))
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f'Error: {exc}\n')
    print('Invoice | Billed | Paid | Balance | Status')
    for identifier, bill, payment, balance, status in rows:
        print(f'{identifier} | {bill:.2f} | {payment:.2f} | {balance:.2f} | {status}')


if __name__ == '__main__':
    main()
