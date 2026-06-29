# Data Cleaning & Analysis Demo

A beginner-friendly Python script that demonstrates a full data pipeline — from raw, messy data all the way to SQL aggregation and a terminal bar chart visualization. No external libraries required.

---

## What It Does

The script walks through five stages using a hardcoded sales dataset:

1. **Raw Dataset** — a realistic messy dataset with common real-world issues
2. **Data Cleaning** — normalizes and filters the data
3. **Load into SQL** — inserts the cleaned data into an in-memory SQLite database
4. **SQL Analysis** — runs aggregation queries (total, average, max, min, grouped by category)
5. **Visualization** — renders a scaled ASCII bar chart in the terminal

---

## Sample Output

```
=== CLEANING SUMMARY ===
Raw row count:     15
Cleaned row count: 9
Rows removed:      6

=== SQL RESULTS ===
Total:   $2355.00
Average: $261.67
Maximum: $1200.00
Minimum: $10.00

=== TOTAL SALES BY CATEGORY ===
Furniture    $1700.00
Electronics  $450.00
Clothing     $180.00
Food         $25.00

=== SALES BY CATEGORY (BAR CHART) ===
Furniture    | ######################################## $1700.00
Electronics  | ##########                               $450.00
Clothing     | ####                                     $180.00
Food         |                                          $25.00
```

---

## Data Issues Handled

The raw dataset intentionally contains common messy-data problems:

| Issue | Example | How It's Handled |
|---|---|---|
| Inconsistent casing | `"electronics"`, `"CLOTHING"` | `.strip().title()` normalization |
| Extra whitespace | `"  Electronics  "`, `"  70  "` | `.strip()` on both fields |
| Invalid values | `"test"` as an amount | `try/except ValueError` — row skipped |
| Missing values | `None` as an amount | `None` check — row skipped |
| Duplicates | Same category + amount repeated | `set()` deduplication |

---

## Requirements

- Python 3.x
- No external dependencies — uses only the built-in `sqlite3` module

---

## Run It

```bash
python analysis.py
```

---

## Project Structure

```
data-analysis/
├── analysis.py   # Main script
└── test.db       # SQLite database file (unused by the script — uses in-memory DB)
```

> **Note:** The script uses an **in-memory SQLite database** (`:memory:`), so no data is persisted between runs. The `test.db` file is not used by `analysis.py`.

---

## Concepts Demonstrated

- Data normalization and cleaning in pure Python
- Deduplication using a `set`
- Loading structured data into SQLite with `executemany`
- SQL aggregation: `SUM`, `AVG`, `MAX`, `MIN`, `GROUP BY`, `ORDER BY`
- Scaling and rendering a terminal bar chart proportionally