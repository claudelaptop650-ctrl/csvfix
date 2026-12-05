# csvfix

A small, dependency-free command-line tool that cleans messy CSV files:
trims whitespace, converts headers to snake_case, drops empty rows and exact duplicates.

```
python3 csvfix.py messy.csv -o clean.csv
python3 csvfix.py messy.csv --keep-duplicates --keep-headers
cat messy.csv | python3 csvfix.py -
```

Run tests with `python3 -m unittest -q test_csvfix`.

Needs only Python 3 (standard library).
