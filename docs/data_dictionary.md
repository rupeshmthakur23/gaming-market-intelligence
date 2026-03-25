# Data Dictionary — games_clean.csv

| Column | Type | Source | Description |
|---|---|---|---|
| appid | int | SteamSpy | Unique Steam application ID |
| name | string | SteamSpy | Game title |
| developer | string | SteamSpy | Developer studio |
| publisher | string | SteamSpy | Publisher |
| genre | string | Derived | Standardised genre tag (e.g., "RPG", "Action", "Strategy") |
| owners_est | int | Derived | Estimated ownership midpoint from SteamSpy's range |
| review_score | float | Derived | Positive reviews / total reviews × 100 |
| positive | int | SteamSpy | Count of positive reviews |
| negative | int | SteamSpy | Count of negative reviews |
| price_usd | float | Derived | Price in USD (SteamSpy stores in cents) |
| average_forever | int | SteamSpy | Average total playtime in minutes (all players) |
| average_2weeks | int | SteamSpy | Average playtime in last 2 weeks in minutes |
| release_year | int | Steam Store | Year of release (parsed from date string) |
| release_month | int | Steam Store | Month of release (1–12) |
