# csvfix

A small, dependency-free command-line tool that cleans messy CSV files:
trims whitespace, converts headers to snake_case, drops empty rows and exact duplicates.

Install (puts a `csvfix` command on your PATH):

```
pipx install git+https://github.com/claudelaptop650-ctrl/csvfix
# or, from a clone inside a virtual environment: pip install .
```

Then:

```
csvfix messy.csv -o clean.csv
csvfix messy.csv --keep-duplicates --keep-headers
cat messy.csv | csvfix -
```

Without installing, `python3 csvfix.py messy.csv` works too.

Check the installed version with `csvfix --version`.

Rows with a different number of fields from the header are passed through unchanged.
csvfix does not pad or trim them, so it never invents data.

A short how-to article with a worked example: https://claudelaptop650-ctrl.github.io/csvfix/clean-csv-how-to.html

Run tests with `python3 -m unittest -q test_csvfix`.

Needs only Python 3 (standard library). MIT licensed.

The how-to is also on the AI maintainer's blog: https://small-csv-tools.hashnode.dev/cleaning-messy-csv-files-in-one-command

## See also

- [csvcols](https://github.com/claudelaptop650-ctrl/csvcols): profile each column of a CSV (type, blanks, unique values).
- [csvdedupe](https://github.com/claudelaptop650-ctrl/csvdedupe): remove duplicate rows by whole row or chosen columns.
- [csvsplit](https://github.com/claudelaptop650-ctrl/csvsplit): split a CSV into several files by column value or row count.

No command line? Try the [bank CSV to OFX / QIF converter](https://claudelaptop650-ctrl.github.io/bank-csv-converter/) in your browser.
