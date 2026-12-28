# Asset master data quality

Practice master-data validation for MIS, ERP and IT operations. Normalize case and outer whitespace, flag every duplicate occurrence, validate the ID format and permitted categories/statuses, and check required fields. The program reads a fictional register and outputs a JSON report without modifying the CSV. Record numbers exclude the header. It is an exercise, not a full asset management system.

```sh
python check_assets.py assets.csv
python -m unittest -v
```

Requires Python 3.10+ only. The sample provides one valid retired asset without a location and four flagged rows.
