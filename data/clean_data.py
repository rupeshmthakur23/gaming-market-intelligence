"""
clean_data.py — Clean and standardise raw data into an analysis-ready dataset.

Merges SteamSpy and Steam Store extracts, parses ownership ranges,
standardises genres, and produces a single clean CSV.

Usage:
    python -m data.clean_data
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent
STEAMSPY_PATH = DATA_DIR / "steamspy_raw.csv"
STORE_PATH = DATA_DIR / "steam_store_raw.csv"
CLEAN_PATH = DATA_DIR / "games_clean.csv"


def parse_owners(owners_str: str) -> int | None:
    """
    Parse SteamSpy's ownership range string into an estimated midpoint.

    Example: '1,000,000 .. 2,000,000' → 1_500_000
    """
    if not isinstance(owners_str, str):
        return None
    parts = owners_str.replace(",", "").split("..")
    if len(parts) != 2:
        return None
    try:
        low = int(parts[0].strip())
        high = int(parts[1].strip())
        return (low + high) // 2
    except ValueError:
        return None


def compute_review_score(positive: int, negative: int) -> float | None:
    """Compute review percentage from positive/negative counts."""
    total = positive + negative
    if total == 0:
        return None
    return round(positive / total * 100, 1)


def standardise_genre(genre_tag: str) -> str:
    """Normalise genre names for consistent grouping."""
    mapping = {
        "free to play": "Free-to-Play",
        "early access": "Early Access",
        "rpg": "RPG",
    }
    return mapping.get(genre_tag.lower(), genre_tag.title())


def parse_release_year(date_str: str) -> int | None:
    """Extract year from Steam's release date string (e.g. 'Oct 25, 2023')."""
    if not isinstance(date_str, str):
        return None
    match = re.search(r"\b(19|20)\d{2}\b", date_str)
    return int(match.group()) if match else None


def parse_release_month(date_str: str) -> int | None:
    """Extract month from Steam's release date string."""
    if not isinstance(date_str, str):
        return None
    months = {
        "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
        "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
    }
    lower = date_str.lower()
    for abbr, num in months.items():
        if abbr in lower:
            return num
    return None


def clean() -> pd.DataFrame:
    """Full cleaning pipeline."""
    print("── Data Cleaning ──────────────────────────────")

    # Load SteamSpy
    if not STEAMSPY_PATH.exists():
        raise FileNotFoundError(
            f"SteamSpy data not found: {STEAMSPY_PATH}\n"
            f"Run: python -m data.collect_steamspy"
        )
    spy = pd.read_csv(STEAMSPY_PATH)
    print(f"  SteamSpy: {len(spy)} rows")

    # Parse ownership
    spy["owners_est"] = spy["owners"].apply(parse_owners)

    # Compute review score
    spy["review_score"] = spy.apply(
        lambda r: compute_review_score(r["positive"], r["negative"]), axis=1
    )

    # Price: SteamSpy stores price in cents
    spy["price_usd"] = spy["price"].fillna(0) / 100.0

    # Standardise genre
    spy["genre"] = spy["genre_tag"].apply(standardise_genre)

    # Merge with Store data if available
    if STORE_PATH.exists():
        store = pd.read_csv(STORE_PATH)
        print(f"  Steam Store: {len(store)} rows")
        df = spy.merge(store, on="appid", how="left")

        # Parse release dates
        df["release_year"] = df["release_date"].apply(parse_release_year)
        df["release_month"] = df["release_date"].apply(parse_release_month)
    else:
        print("  ⚠ Steam Store data not found — skipping enrichment")
        df = spy.copy()
        df["release_year"] = None
        df["release_month"] = None

    # Select and rename final columns
    clean_cols = [
        "appid", "name", "developer", "publisher", "genre",
        "owners_est", "review_score", "positive", "negative",
        "price_usd", "average_forever", "average_2weeks",
        "release_year", "release_month",
    ]
    existing = [c for c in clean_cols if c in df.columns]
    df_clean = df[existing].copy()

    # Drop games with no name or no ownership data
    df_clean = df_clean.dropna(subset=["name"])
    df_clean = df_clean[df_clean["name"].str.strip() != ""]

    # Save
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(CLEAN_PATH, index=False)
    print(f"\n✓ Cleaned dataset: {len(df_clean)} games → {CLEAN_PATH}")
    return df_clean


if __name__ == "__main__":
    clean()
