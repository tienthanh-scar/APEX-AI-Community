"""Offline OHLC validation for APEX AI Community."""
import argparse
import csv
import math
import sys


def validate(rows, interval=300):
    """Validate ordered (timestamp, open, high, low, close) rows lazily."""
    if interval <= 0:
        raise ValueError("interval must be positive")
    last = 0
    for index, row in enumerate(rows, 1):
        try:
            timestamp, op, high, low, close = row
            t = int(str(timestamp))
            o, h, l, c = map(float, (op, high, low, close))
        except (TypeError, ValueError) as exc:
            raise ValueError(f"row {index}: expected integer time and four prices") from exc
        if t <= last or t % interval:
            raise ValueError(f"row {index}: time must increase and align to {interval}s")
        if not all(math.isfinite(p) and p > 0 for p in (o, h, l, c)):
            raise ValueError(f"row {index}: prices must be positive and finite")
        if not l <= min(o, c) <= max(o, c) <= h:
            raise ValueError(f"row {index}: open or close outside low-high range")
        yield t, o, h, l, c
        last = t
    if not last:
        raise ValueError("no candles")


def read_csv(stream, interval=300):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != ["timestamp", "open", "high", "low", "close"]:
        raise ValueError("expected header timestamp,open,high,low,close")
    yield from validate(reader, interval)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--interval", type=int, default=300, help="seconds per candle")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as stream:
            count = sum(1 for _ in read_csv(stream, args.interval))
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(1, f"Invalid input: {exc}\n")
    print(f"OK: {count} candles validated")


if __name__ == "__main__":
    main()
