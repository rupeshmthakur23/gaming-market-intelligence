# Sample Data Extracts

The analysis scripts support two data modes:

1. **Live collection:** Run the collectors to fetch fresh data from the APIs.
2. **Saved extracts:** Place CSV files in this directory for offline analysis.

## Expected Files

| File | Source | Rows (typical) | Description |
|---|---|---|---|
| `steamspy_raw.csv` | SteamSpy API | 2,000–5,000 | Game ownership, reviews, prices by genre |
| `steam_store_raw.csv` | Steam Store API | 200–300 | Release dates, categories, platforms |
| `games_clean.csv` | `clean_data.py` | 2,000–4,000 | Merged and cleaned analysis-ready dataset |

## Creating a Sample Extract Manually

If the APIs are unavailable, you can create a minimal `steamspy_raw.csv` with these columns:

```csv
appid,name,developer,publisher,owners,average_forever,average_2weeks,positive,negative,price,genre_tag
730,Counter-Strike 2,Valve,Valve,"50000000 .. 100000000",12000,600,7200000,380000,0,Action
570,Dota 2,Valve,Valve,"100000000 .. 200000000",28000,900,1500000,400000,0,Free to Play
292030,The Witcher 3,CD PROJEKT RED,CD PROJEKT RED,"20000000 .. 50000000",3200,120,600000,20000,3999,RPG
```

The cleaning script will handle the rest.
