"""
collect_steam_store.py — Enrich game data with metadata from the Steam Store API.

The Steam Store API provides release dates, detailed descriptions, categories,
and genre tags that SteamSpy does not include. This script reads appids from
the SteamSpy extract and fetches additional metadata.

Rate limit: ~200 requests per 5 minutes. The script respects this with delays.

Usage:
    python -m data.collect_steam_store              # enrich from API
    python -m data.collect_steam_store --use-saved   # use saved extract
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import pandas as pd
import requests

# ── Configuration ────────────────────────────────────────────────────────────

STORE_API = "https://store.steampowered.com/api/appdetails"
DATA_DIR = Path(__file__).resolve().parent
STEAMSPY_PATH = DATA_DIR / "steamspy_raw.csv"
OUTPUT_PATH = DATA_DIR / "steam_store_raw.csv"

REQUEST_DELAY = 1.5
REQUEST_TIMEOUT = 10
MAX_GAMES = 300  # limit to keep collection manageable


# ── API collection ───────────────────────────────────────────────────────────


def fetch_app_details(appid: int) -> dict | None:
    """Fetch store metadata for a single game."""
    try:
        resp = requests.get(
            STORE_API, params={"appids": appid}, timeout=REQUEST_TIMEOUT
        )
        resp.raise_for_status()
        data = resp.json()
        entry = data.get(str(appid), {})
        if not entry.get("success"):
            return None

        info = entry["data"]
        release = info.get("release_date", {})

        return {
            "appid": appid,
            "type": info.get("type", ""),
            "release_date": release.get("date", ""),
            "coming_soon": release.get("coming_soon", False),
            "categories": ", ".join(c["description"] for c in info.get("categories", [])),
            "genres_store": ", ".join(g["description"] for g in info.get("genres", [])),
            "platforms_windows": info.get("platforms", {}).get("windows", False),
            "platforms_mac": info.get("platforms", {}).get("mac", False),
            "platforms_linux": info.get("platforms", {}).get("linux", False),
            "metacritic_score": info.get("metacritic", {}).get("score"),
        }
    except (requests.RequestException, KeyError):
        return None


def collect_store_data(appids: list[int]) -> pd.DataFrame:
    """Fetch store metadata for a list of appids."""
    records = []
    total = min(len(appids), MAX_GAMES)

    for i, appid in enumerate(appids[:MAX_GAMES], 1):
        print(f"  [{i}/{total}] appid={appid}...", end=" ", flush=True)
        details = fetch_app_details(appid)
        if details:
            records.append(details)
            print("✓")
        else:
            print("skipped")
        time.sleep(REQUEST_DELAY)

    return pd.DataFrame(records)


# ── Main ─────────────────────────────────────────────────────────────────────


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect Steam Store metadata")
    parser.add_argument("--use-saved", action="store_true",
                        help="Use saved CSV extract instead of live API")
    args = parser.parse_args()

    if args.use_saved:
        if not OUTPUT_PATH.exists():
            print(f"✗ Saved extract not found: {OUTPUT_PATH}")
            return
        df = pd.read_csv(OUTPUT_PATH)
        print(f"✓ Loaded saved extract: {len(df)} games")
    else:
        if not STEAMSPY_PATH.exists():
            print(f"✗ SteamSpy data not found. Run collect_steamspy.py first.")
            return

        spy_df = pd.read_csv(STEAMSPY_PATH)
        appids = spy_df["appid"].dropna().astype(int).tolist()
        print(f"── Steam Store Collection ({min(len(appids), MAX_GAMES)} games) ──")

        df = collect_store_data(appids)
        if df.empty:
            print("✗ No data collected.")
            return
        df.to_csv(OUTPUT_PATH, index=False)
        print(f"\n✓ Saved {len(df)} games → {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
