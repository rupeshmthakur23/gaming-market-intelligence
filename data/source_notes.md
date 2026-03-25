# Data Source Notes

## SteamSpy API

- **URL:** https://steamspy.com/api.php
- **Rate limit:** ~4 requests per second (be conservative — use 1.2s delays)
- **Reliability:** Occasionally returns empty results or 500 errors. The collector handles this gracefully.
- **Coverage:** Estimates for all games on Steam, based on achievement data and public profiles.
- **Caveat:** Ownership estimates are ranges, not exact numbers. We use the midpoint as an estimate. Since Valve restricted public profile data in 2018, SteamSpy's accuracy has decreased. Use for directional analysis, not precise figures.

## Steam Store API

- **URL:** https://store.steampowered.com/api/appdetails?appids={appid}
- **Rate limit:** ~200 requests per 5 minutes
- **Coverage:** Official metadata for every game on Steam (release dates, categories, genres, platforms, Metacritic scores where available).
- **Caveat:** Regional pricing means the price field may vary. We use the default (USD) region.

## Public Market Reports

Summary statistics from Newzoo, Statista, and industry press are referenced in the reports but not programmatically collected. These provide context for market size ($180B+ global gaming market), platform splits, and regional trends.

## Refresh Instructions

To refresh the data:

```bash
python -m data.collect_steamspy           # ~15 seconds
python -m data.collect_steam_store        # ~8 minutes (rate limited)
python -m data.clean_data                 # ~2 seconds
```

To use saved extracts instead (if API is down):

```bash
python -m data.collect_steamspy --use-saved
python -m data.clean_data
```
