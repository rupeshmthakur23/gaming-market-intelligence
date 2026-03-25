"""
utils.py — Shared utilities for analysis modules.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
CLEAN_DATA_PATH = DATA_DIR / "games_clean.csv"
SAMPLE_DATA_PATH = DATA_DIR / "sample_games_clean.csv"


def load_clean_data() -> pd.DataFrame:
    """Load the cleaned games dataset. Falls back to sample data if full dataset is missing."""
    if CLEAN_DATA_PATH.exists():
        return pd.read_csv(CLEAN_DATA_PATH)
    if SAMPLE_DATA_PATH.exists():
        print("  Using sample dataset (sample_games_clean.csv)")
        return pd.read_csv(SAMPLE_DATA_PATH)
    raise FileNotFoundError(
        f"No data found. Expected one of:\n"
        f"  {CLEAN_DATA_PATH}\n"
        f"  {SAMPLE_DATA_PATH}\n"
        f"Run: python -m data.clean_data  (or use the included sample)"
    )


def save_report(filename: str, content: str) -> Path:
    """Write a markdown report to the reports directory."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    path = REPORTS_DIR / filename
    path.write_text(content, encoding="utf-8")
    print(f"  Report saved → {path}")
    return path


def fmt_number(n: float | int) -> str:
    """Format a number with thousands separators."""
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.0f}K"
    return str(int(n))
