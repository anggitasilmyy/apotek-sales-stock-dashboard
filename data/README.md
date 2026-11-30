# Data

The dashboard reads four CSV files. The full dataset is about 100 MB, so it is **not stored in the git history**.

| File | Rows (full) | Rows (sample) |
|---|---|---|
| `fact_sales.csv` | 627,389 | 47,738 |
| `fact_stock.csv` | 775,560 | 55,777 |
| `dim_product.csv` | 4,067 | 4,067 |
| `dim_date.csv` | 1,096 | 1,096 |

## Sample (`data/sample`)

Contains all sales and stock rows of **Q4 2025 (1 Oct – 31 Dec 2025)** plus the complete dimension tables. It is about 8 MB, small enough to keep in the repository, and it is enough to open the report and see every visual work. Year-over-year and prior-year figures are empty because there is no earlier data, and totals cover Q4 2025 only.

## Full dataset

The full 2023–2025 data is attached to the repository as a release asset: `apotek-data-full.zip` (see the *Releases* page). Unzip it to a folder such as `data/full/` (this folder is ignored by git) and point the `BasePath` parameter to it.

All numbers in the README and in [docs/data_quality.md](../docs/data_quality.md) refer to the full dataset and can be reproduced with:

```bash
python scripts/validate_data.py --data data/full
```

Column descriptions are in [docs/data_dictionary.md](../docs/data_dictionary.md).

## Privacy and terms of use

- Suppliers and cashiers are replaced by codes (`Supplier 014`, `Kasir 02`). The data contains no customer information.
- Product names, dates, invoice numbers and amounts come from a real pharmacy.
- The data is shared for demonstration and portfolio purposes only. Please do not redistribute it or use it commercially.
