"""
run_all.py — Reproduce the full analysis from the sample dataset.

Usage:
    python run_all.py
"""

import subprocess
import sys


STEPS = [
    ("Genre Trends",          [sys.executable, "-m", "analysis.genre_trends"]),
    ("Price vs Reviews",      [sys.executable, "-m", "analysis.price_vs_reviews"]),
    ("Competitive Benchmark", [sys.executable, "-m", "analysis.competitive_benchmark", "--genre", "RPG", "--top", "5"]),
    ("Release Timing",        [sys.executable, "-m", "analysis.release_timing"]),
]


def main() -> None:
    print("=" * 60)
    print("  Gaming Market Intelligence — Full Analysis Run")
    print("=" * 60)
    print()

    failed = []
    for name, cmd in STEPS:
        print(f"▸ {name}")
        result = subprocess.run(cmd, capture_output=False)
        if result.returncode != 0:
            failed.append(name)
        print()

    print("=" * 60)
    if failed:
        print(f"  ✗ {len(failed)} step(s) failed: {', '.join(failed)}")
    else:
        print("  ✓ All analyses complete. Check reports/ for outputs.")
    print("=" * 60)


if __name__ == "__main__":
    main()
