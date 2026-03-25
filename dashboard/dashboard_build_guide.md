# Dashboard Build Guide — Power BI / Looker Studio

> How to turn the analysis outputs into an interactive dashboard.

## Recommended Tool

**Power BI Desktop** (free) or **Looker Studio** (free, browser-based). Both connect to CSV files directly.

## Data Source

Connect to `data/games_clean.csv`. This is the single analysis-ready dataset produced by `python -m data.clean_data`.

## Dashboard Pages

### Page 1: Market Overview

**Purpose:** High-level market snapshot for executives.

| Visual | Data | Notes |
|---|---|---|
| KPI cards | Total games, total estimated players, avg review score | Top of page |
| Bar chart | Top 10 genres by total ownership | Horizontal, sorted descending |
| Donut chart | Price band distribution (free / $0–10 / $10–20 / $20+) | Show percentages |

### Page 2: Genre Deep Dive

**Purpose:** Compare genres on multiple dimensions.

| Visual | Data | Notes |
|---|---|---|
| Scatter plot | X = median price, Y = avg review, size = total ownership | One bubble per genre |
| Stacked bar | Game count by genre, coloured by price band | Shows genre composition |
| Slicer | Filter by genre | Drives all visuals on the page |

### Page 3: Release Timing

**Purpose:** When to launch.

| Visual | Data | Notes |
|---|---|---|
| Line chart | Release count by month | Shows seasonal patterns |
| Grouped bar | Avg review by month + median ownership by month | Dual axis |
| Heat map | Release year × month with colour = avg review | If year data available |

### Page 4: Competitive Benchmark

**Purpose:** Head-to-head comparison of 5 games.

| Visual | Data | Notes |
|---|---|---|
| Table | Game name, developer, owners, price, review %, playtime | Sortable |
| Radar chart | Normalised scores for price, review, ownership, playtime | One line per game |
| KPI cards | Competitive averages for price, review, ownership | Context bar |

## Formatting Guidelines

- Use a dark theme with accent colours (gaming-appropriate)
- Title every visual with a question it answers ("Which genres have the highest ownership?")
- Include data source footnote on each page
- Export as PDF for the GitHub repo

## File to Commit

Export the dashboard as a `.pbix` file (Power BI) or share a Looker Studio link. Place in `dashboard/` directory. If using Looker Studio, include a screenshot in `screenshots/`.
