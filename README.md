# APEX AI Community

Check historical OHLC candles before replaying a dataset. This standalone Python
tool adapts the input validation step from APEX AI. It runs locally with the
standard library and needs no broker account, API key or network connection.

## Quick start

With Python 3.10 or newer, run these commands from the project directory.

~~~sh
python apex_replay.py example.csv
python -m unittest -v
~~~

The synthetic sample prints `OK: 3 candles validated`. To check one-minute
data, use `python apex_replay.py candles.csv --interval 60`.

## Input contract

Use a UTF-8 CSV with this exact header and UTC Unix timestamps in seconds.

~~~csv
timestamp,open,high,low,close
1704067200,100,104,98,103
~~~

- Timestamps must be positive, strictly increasing and aligned to the interval
  (300 seconds by default). Gaps are allowed for market closures.
- All prices must be positive finite numbers. The low and high must contain
  both the opening and closing prices.
- The command streams the file and exits with code 1 on invalid input.
  Row numbers start at 1 after the header. Fix the first error and rerun.

## Python usage

~~~python
from apex_replay import read_csv

with open("example.csv", encoding="utf-8-sig", newline="") as source:
    for timestamp, op, high, low, close in read_csv(source):
        print(timestamp, close)
~~~

Validation happens as rows are read. Consume the entire iterator to check
the whole file. These checks cannot detect inaccurate quotes or missing
sessions. This release covers data validation only.

## Contributing

For a bug report, include a minimal synthetic CSV, the interval and the
expected result. Please keep account exports and credentials out of issues.
