---
name: Watchlist
description: Manage a stock watchlist and retrieve news for tracked tickers via a local Python script.
version: "0.1"
---

# Watchlist: Watchlist Manager & News Feed

## Purpose
Add, remove, and view stock tickers on a watchlist, and fetch the latest news for any ticker or your entire watchlist using `watchlist.py`.

## When to use
Use this skill when the user asks to:
- Add one or more tickers to the watchlist
- Remove a ticker from the watchlist
- View the current watchlist
- Get news for one or more specific tickers
- Get news for the entire watchlist

Do not use this skill for:
- Price quotes, charts, fundamentals, or options chains (different tools/skills)

## Requirements
- `python3` is available in the runtime environment
- `yfinance` is installed (`pip3 install yfinance --break-system-packages`)
- `watchlist.py` exists in this skill directory
- The script must be able to run non-interactively

## How to run
```bash
# Watchlist Management
python3 watchlist.py add --ticker AAPL                  # Add a single ticker
python3 watchlist.py add --tickers AAPL GOOG MSFT       # Add multiple tickers
python3 watchlist.py delete --ticker AAPL               # Remove a ticker
python3 watchlist.py view                               # View the watchlist

# News
python3 watchlist.py news                               # News for entire watchlist
python3 watchlist.py news --ticker AAPL                 # News for a single ticker
python3 watchlist.py news --tickers AAPL GOOGL TSLA     # News for multiple tickers
```

## News output format
Each article is printed under its ticker heading and includes:
- Publication date
- Title
- Summary
- URL

## Notes
- The `news` command with no arguments defaults to all tickers in the watchlist
- `--ticker` can be repeated for multiple tickers; `--tickers` accepts a space-separated list
- If the watchlist is empty and no tickers are specified, `news` will return nothing