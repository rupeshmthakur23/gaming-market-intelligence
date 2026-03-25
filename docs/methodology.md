# Methodology

## Data Collection

1. **SteamSpy API** — Collected top games across 12 genre categories. Deduplicated by appid (games appear in multiple genres).
2. **Steam Store API** — Enriched with release dates, platform support, categories, and Metacritic scores where available.
3. **Manual enrichment** — Public market size figures from Newzoo and industry reports are referenced in the briefing but not programmatically collected.

## Data Cleaning

- **Ownership estimates:** SteamSpy provides ranges (e.g., "1,000,000 .. 2,000,000"). We use the midpoint as a point estimate. This is directional, not precise.
- **Review scores:** Computed as `positive / (positive + negative) * 100`. Games with fewer than 10 reviews are excluded from review-based analyses.
- **Prices:** Converted from cents to USD. Regional pricing variations are not captured.
- **Release dates:** Parsed from Steam Store's free-text date field. Some games have partial or missing dates.

## Analysis Approach

- **Genre trends:** Grouped by SteamSpy's primary genre tag. Games with multiple genres are assigned to their collection genre (first match).
- **Price bands:** Eight bands from Free to $60+, chosen to align with common pricing tiers on Steam.
- **Competitive benchmarks:** Top N games by ownership within a genre. Configurable via CLI.
- **Release timing:** Based on Steam Store release dates. Only games with parseable month values are included.

## Limitations

- SteamSpy estimates have decreased in accuracy since Valve restricted public profile data in 2018. All ownership figures should be treated as directional estimates with ±30% uncertainty.
- The dataset represents a snapshot in time, not a longitudinal trend. "Growth" claims are based on cross-sectional analysis (comparing newer vs older games), not time-series tracking.
- Review scores are subject to review bombing and seasonal effects. A single data point does not capture sentiment trajectory.
- The analysis covers Steam only. Console-exclusive and mobile-only titles are not represented.

## Reproducibility

All analysis scripts read from `data/games_clean.csv` and write markdown reports to `reports/`. To reproduce:

```bash
python -m data.collect_steamspy
python -m data.collect_steam_store
python -m data.clean_data
python -m analysis.genre_trends
python -m analysis.price_vs_reviews
python -m analysis.competitive_benchmark
python -m analysis.release_timing
```
