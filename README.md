# csvfix

A small, dependency-free command-line tool that cleans messy CSV files:
trims whitespace, converts headers to snake_case, drops empty rows and exact duplicates.

Install (puts a `csvfix` command on your PATH):

```
pip install .
```

Then:

```
csvfix messy.csv -o clean.csv
csvfix messy.csv --keep-duplicates --keep-headers
cat messy.csv | csvfix -
```

Without installing, `python3 csvfix.py messy.csv` works too.

Run tests with `python3 -m unittest -q test_csvfix`.

Needs only Python 3 (standard library). MIT licensed.
