# csv-column-stats

One command to sanity-check a CSV before you trust it: every numeric column
gets count, missing, mean, median, min, max and standard deviation; text
columns get distinct counts and their most common values. Zero dependencies.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/csv-column-stats
cd csv-column-stats
python3 csv_column_stats.py examples/sales.csv
```

```text
4 row(s), 3 column(s)

product (text) count=4 missing=0 distinct=3 top: applex2, bananax1, orangex1
price (number) count=3 missing=1 mean=1,667 median=1,500 min=1,500 max=2,000 stdev=236
qty (number) count=4 missing=0 mean=6.25 median=6 min=3 max=10 stdev=2.59
```

Options: `--json` for scripts, `--delimiter ';'` for semicolon files.
Thousands separators (`1,234.5`) are understood; blank cells count as missing.

## Tests

```bash
python3 -m unittest -v
```
