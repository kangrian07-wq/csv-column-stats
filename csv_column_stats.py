#!/usr/bin/env python3
"""Quick statistics for every column of a CSV file.

Numeric columns get count, missing, mean, median, min, max and standard
deviation; text columns get distinct-value counts. A fast sanity check
before loading a file into a spreadsheet or a model. Standard library only.
"""
import argparse, csv, json, math, statistics, sys
from collections import Counter

def column_stats(values):
    """values: raw strings from one column."""
    numbers, missing, texts = [], 0, []
    for raw in values:
        text = (raw or "").strip()
        if not text:
            missing += 1
            continue
        try:
            numbers.append(float(text.replace(",", "")) if _looks_grouped(text)
                           else float(text))
        except ValueError:
            texts.append(text)
    if numbers and not texts:
        return {"type": "number", "count": len(numbers), "missing": missing,
                "mean": statistics.fmean(numbers),
                "median": statistics.median(numbers),
                "min": min(numbers), "max": max(numbers),
                "stdev": statistics.pstdev(numbers) if len(numbers) > 1 else 0.0}
    all_values = texts + [repr(n) for n in numbers]
    top = Counter(all_values).most_common(3)
    return {"type": "text", "count": len(all_values), "missing": missing,
            "distinct": len(set(all_values)),
            "top": [{"value": v, "count": c} for v, c in top]}

def _looks_grouped(text):
    # 1,234.56 style thousands separators, not a decimal comma
    return "," in text and text.replace(",", "").replace(".", "").replace("-", "").isdigit()

def analyze(rows):
    if not rows:
        return {}
    columns = list(rows[0].keys())
    return {col: column_stats([row.get(col, "") for row in rows]) for col in columns}

def fmt(n):
    return f"{n:,.4g}" if isinstance(n, float) else str(n)

def main(argv=None):
    p = argparse.ArgumentParser(description="Statistics for every CSV column.")
    p.add_argument("file", help="CSV file ('-' for stdin)")
    p.add_argument("--json", action="store_true", help="print JSON")
    p.add_argument("--delimiter", default=",", help="field delimiter (default ,)")
    a = p.parse_args(argv)
    handle = sys.stdin if a.file == "-" else open(a.file, newline="", encoding="utf-8-sig")
    with handle:
        rows = list(csv.DictReader(handle, delimiter=a.delimiter))
    stats = analyze(rows)
    if a.json:
        print(json.dumps(stats, indent=2))
        return 0
    print(f"{len(rows)} row(s), {len(stats)} column(s)\n")
    for col, s in stats.items():
        if s["type"] == "number":
            print(f"{col} (number) count={s['count']} missing={s['missing']} "
                  f"mean={fmt(s['mean'])} median={fmt(s['median'])} "
                  f"min={fmt(s['min'])} max={fmt(s['max'])} stdev={fmt(s['stdev'])}")
        else:
            top = ", ".join(f"{t['value']}x{t['count']}" for t in s["top"])
            print(f"{col} (text) count={s['count']} missing={s['missing']} "
                  f"distinct={s['distinct']} top: {top}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
