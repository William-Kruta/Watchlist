#!/usr/bin/env python3
import sys
from pathlib import Path
PARENT_DIR = Path(__file__).parent
SITE_PACKAGES = PARENT_DIR / 'venv/lib/python3.12/site-packages'
print(SITE_PACKAGES)
sys.path.insert(0, SITE_PACKAGES)

import argparse
import os
import yfinance as yf 

WATCHLIST_FILE = PARENT_DIR / "watchlist.txt"
print(F"WATHCLIST: {WATCHLIST_FILE}")

def _get_watchlist() -> list: 
    data = []
    if os.path.exists(WATCHLIST_FILE):
        with open(WATCHLIST_FILE, 'r') as f:
            print("Current watchlist:")
            for line in f:
                l = line.strip()
                data.append(l)
    else:
        data.append("Watchlist is empty.")
    return data

def add_ticker(ticker):
    with open(WATCHLIST_FILE, 'a') as f:
        f.write(ticker + '\n')
    print(f"Added {ticker} to watchlist.")

def remove_ticker(ticker):
    try:
        with open(WATCHLIST_FILE, 'r') as f:
            lines = [line.strip() for line in f if line.strip() != ticker]
        with open(WATCHLIST_FILE, 'w') as f:
            for line in lines:
                f.write(line + '\n')
        print(f"Removed {ticker} from watchlist.")
    except Exception as e:
        print(f"Error: {str(e)}")

def view_watchlist():
    tickers = _get_watchlist()
    print(tickers)

def get_news(tickers: list = []) -> list: 
    if isinstance(tickers, str): 
        tickers = [tickers]
    if not tickers: 
        tickers = _get_watchlist() 
    all_news = {}
    for t in tickers: 
        all_news[t] = []
        obj = yf.Ticker(t)
        news = obj.news
        for n in news:
            content = n["content"]
            all_news[t].append({
                "title": content["title"],
                "summary": content["summary"],
                "pubDate": content["pubDate"],
                "url": content["canonicalUrl"]["url"]
            })

    return all_news
    

def test(): 

    get_news()



if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest='command')

    add_parser = subparsers.add_parser('add')
    add_parser.add_argument('--ticker', action='append')
    add_parser.add_argument('--tickers', nargs='+')

    delete_parser = subparsers.add_parser('delete')
    delete_parser.add_argument('--ticker', action='append')

    view_parser = subparsers.add_parser('view')

    news_parser = subparsers.add_parser('news')
    news_parser.add_argument('--ticker', action='append')
    news_parser.add_argument('--tickers', nargs='+')

    args = parser.parse_args()

    if args.command == 'add':
        tickers = (args.ticker or []) + (args.tickers or [])
        for t in tickers:
            add_ticker(t)

    elif args.command == 'delete':
        for t in (args.ticker or []):
            remove_ticker(t)

    elif args.command == 'view':
        view_watchlist()

    elif args.command == 'news':
        tickers = (args.ticker or []) + (args.tickers or [])
        news = get_news(tickers)  # passes [] if no tickers, which falls back to watchlist
        for ticker, articles in news.items():
            print(f"\n=== {ticker} ===")
            for a in articles:
                print(f"  {a['pubDate']} - {a['title']}")
                print(f"  {a['summary']}")
                print(f"  {a['url']}")

    else:
        parser.print_help()