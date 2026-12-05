#!/usr/bin/env python3
"""csvfix: clean messy CSV files from the command line.

Steps (all on by default, each can be turned off):
  - trim whitespace in every cell
  - turn headers into snake_case (e.g. "First Name " -> "first_name")
  - drop fully empty rows
  - drop exact duplicate rows (after trimming)

Usage:
  csvfix input.csv [-o output.csv] [--keep-duplicates] [--keep-empty] [--keep-headers]
"""
import argparse
import csv
import io
import re
import sys

__version__ = "0.1.0"


def snake_case(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")


def clean_rows(rows, *, normalize_headers=True, drop_empty=True, drop_duplicates=True):
    """Return cleaned rows (list of lists). First row is treated as header."""
    cleaned = [[cell.strip() for cell in row] for row in rows]
    if drop_empty:
        # Leading blank lines must not become the header row.
        while cleaned and not any(cleaned[0]):
            cleaned.pop(0)
    if not cleaned:
        return cleaned

    if normalize_headers:
        cleaned[0] = [snake_case(h) for h in cleaned[0]]

    header, body = cleaned[0], cleaned[1:]
    if drop_empty:
        body = [row for row in body if any(cell for cell in row)]
    if drop_duplicates:
        seen, unique = set(), []
        for row in body:
            key = tuple(row)
            if key not in seen:
                seen.add(key)
                unique.append(row)
        body = unique
    return [header] + body


def clean_text(text: str, **options) -> str:
    rows = list(csv.reader(io.StringIO(text)))
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(clean_rows(rows, **options))
    return out.getvalue()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Clean messy CSV files.")
    parser.add_argument("--version", action="version", version=f"csvfix {__version__}")
    parser.add_argument("input", help="input CSV path, or - for stdin")
    parser.add_argument("-o", "--output", help="output path (default: stdout)")
    parser.add_argument("--keep-headers", action="store_true", help="do not snake_case headers")
    parser.add_argument("--keep-empty", action="store_true", help="keep empty rows")
    parser.add_argument("--keep-duplicates", action="store_true", help="keep duplicate rows")
    args = parser.parse_args(argv)

    if args.input == "-":
        text = sys.stdin.read()
    else:
        try:
            with open(args.input, newline="", encoding="utf-8-sig") as fh:
                text = fh.read()
        except OSError as exc:
            sys.stderr.write(f"csvfix: cannot read {args.input}: {exc.strerror}\n")
            return 1

    result = clean_text(
        text,
        normalize_headers=not args.keep_headers,
        drop_empty=not args.keep_empty,
        drop_duplicates=not args.keep_duplicates,
    )

    if args.output:
        with open(args.output, "w", newline="", encoding="utf-8") as fh:
            fh.write(result)
    else:
        sys.stdout.write(result)
    return 0


def cli():
    sys.exit(main())


if __name__ == "__main__":
    cli()
