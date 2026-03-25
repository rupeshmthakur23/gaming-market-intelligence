"""
collect_steamspy.py — Collect game data from the SteamSpy API.

SteamSpy provides estimated ownership, player counts, prices, and review
scores for games on Steam. The API is free but rate-limited and occasionally
unstable, so this script supports two modes:

  1. Live collection (default): Fetches from the API and saves to CSV.
  2. Saved extract: Reads from a previously saved CSV when the API is down.

Usage:
    python -m data.collect_steamspy              # live collection
    python -m data.collect_steamspy --use-saved   # use saved extract
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import pandas as pd
import requests

# ── Configuration ────────────────────────────────────────────────────────────

API_BASE = "https://steamspy.com/api.php"
OUTPUT_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = OUTPUT_DIR / "steamspy_raw.csv"

# SteamSpy genre pages to collect (top genres by market size)
GENRES_TO_COLLECT = [
    "Action", "Adventure", "RPG", "Strategy", "Simulation",
    "Indie", "Casual", "Racing", "Sports", "Puzzle",
    "Free to Play", "Early Access",
]

REQUEST_DELAY = 1.2  # seconds between API calls (respect rate limits)
REQUEST_TIMEOUT = 15


# ── API collection ───────────────────────────────────────────────────────────


def fetch_genre_page(genre: str) -> list[dict]:
    """Fetch the top games for a genre from SteamSpy."""
    params = {"request": "genre", "genre": genre}
    try:
        resp = requests.get(API_BASE, params=params, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()

        games = []
        for appid, info in data.items():
            games.append({
                "appid": int(appid),
                "name": info.get("name", ""),
                "developer": info.get("developer", ""),
                "publisher": info.get("publisher", ""),
                "owners": info.get("owners", ""),
                "average_forever": info.get("average_forever", 0),
                "average_2weeks": info.get("average_2weeks", 0),
                "positive": info.get("positive", 0),
                "negative": info.get("negative", 0),
                "price": info.get("price", 0),
                "genre_tag": genre,
            })
        return games

    except requests.RequestException as e:
        print(f"  ⚠ Failed to fetch genre '{genre}': {e}")
        return []


def collect_all_genres() -> pd.DataFrame:
    """Collect data across all configured genres."""
    all_games = []
    for genre in GENRES_TO_COLLECT:
        print(f"  Fetching: {genre}...", end=" ", flush=True)
        games = fetch_genre_page(genre)
        all_games.extend(games)
        print(f"{len(games)} games")
        time.sleep(REQUEST_DELAY)

    df = pd.DataFrame(all_games)
    # Deduplicate — games appear in multiple genres
    df = df.drop_duplicates(subset=["appid"], keep="first")
    return df


# ── Main ─────────────────────────────────────────────────────────────────────


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect SteamSpy data")
    parser.add_argument("--use-saved", action="store_true",
                        help="Use saved CSV extract instead of live API")
    args = parser.parse_args()

    if args.use_saved:
        if not OUTPUT_PATH.exists():
            print(f"✗ Saved extract not found: {OUTPUT_PATH}")
            print("  Run without --use-saved first, or place a CSV at that path.")
            return
        df = pd.read_csv(OUTPUT_PATH)
        print(f"✓ Loaded saved extract: {len(df)} games from {OUTPUT_PATH}")
    else:
        print("── SteamSpy Collection ────────────────────────")
        df = collect_all_genres()
        if df.empty:
            print("✗ No data collected. API may be down — try --use-saved.")
            return
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        df.to_csv(OUTPUT_PATH, index=False)
        print(f"\n✓ Saved {len(df)} unique games → {OUTPUT_PATH}")

    print(f"  Columns: {list(df.columns)}")
    print(f"  Genres:  {df['genre_tag'].nunique()} unique")


if __name__ == "__main__":
    main()
