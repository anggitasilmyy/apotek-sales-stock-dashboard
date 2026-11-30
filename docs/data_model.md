# Data model

The semantic model is a **star schema** with two fact tables that share the same two dimensions, plus a table that only holds measures.

```mermaid
erDiagram
    dim_date    ||--o{ fact_sales : "Date"
    dim_date    ||--o{ fact_stock : "Date"
    dim_product ||--o{ fact_sales : "DrugCode"
    dim_product ||--o{ fact_stock : "DrugCode"

    dim_date {
        date Date PK
        int Year
        int MonthNum
        string Month
        string YearMonth
        string Quarter
        int DayOfWeekNum
        string DayOfWeek
        int WeekNum
        int IsWeekend
    }
    dim_product {
        string DrugCode PK
        string DrugName
        string Category
        string DrugClass
        string Manufacturer
        string DrugType
        string BaseUnit
    }
    fact_sales {
        date Date FK
        int Hour
        string InvoiceNumber
        string ShiftPeriod
        string CashierID
        string DrugCode FK
        double Quantity
        string Unit
        int UnitPrice
        int DiscountAmount
        int ServiceFee
        int PackagingFee
        string PaymentType
        int TotalPrice
    }
    fact_stock {
        date Date FK
        int Hour
        string DocumentNumber
        string TransactionGroup
        string SupplierName
        string DrugCode FK
        int StockIn
        int StockOut
        int RemainingStock
        string Unit
        int RowId
    }
```

| Table | Grain | Rows (full data) |
|---|---|---|
| `fact_sales` | one invoice line (invoice × drug) | 627,389 |
| `fact_stock` | one stock-ledger movement (document × drug) | 774,904 after removing test rows |
| `dim_product` | one drug | 4,067 |
| `dim_date` | one calendar day, 2023-01-01 to 2025-12-31 | 1,096 |
| `_Measures` | holds the 40 DAX measures, no data | – |

## Relationships

All four relationships are many-to-one, single direction, from the dimension to the fact table:

- `dim_date[Date]` → `fact_sales[Date]` and `fact_stock[Date]`
- `dim_product[DrugCode]` → `fact_sales[DrugCode]` and `fact_stock[DrugCode]`

Because both facts share the same dimensions, a slicer on year, category or drug filters sales and stock together. That is what makes cross-fact measures such as **Days of Cover** (stock ÷ sales rate) possible. Slicers on `TransactionGroup` and `SupplierName` only affect the stock fact.

`dim_date` is marked as a date table (`Date` is the key) and `Month` is sorted by `MonthNum`, `DayOfWeek` by `DayOfWeekNum`.

## Power Query (ETL)

Each table is loaded from a CSV file in the folder given by the `BasePath` parameter.

| Table | Transformations |
|---|---|
| `dim_date` | Column types only |
| `dim_product` | `-` is replaced by readable labels: `Category` → *Tanpa Kategori*, `DrugClass` → *Non-Golongan*, `Manufacturer` → *Tanpa Pabrik* |
| `fact_sales` | Column types only |
| `fact_stock` | Rows with `TransactionGroup = "Test Entry"` are removed (656 test rows); an index column `RowId` is added |

`RowId` follows the file order, which is chronological. The **Latest Stock** measure uses `MAX(RowId)` to find the last movement of a drug and reads its `RemainingStock`, so the CSV must stay in chronological order.

## Why these choices

- **Star schema with shared dimensions**: simple relationships, fast DAX, and one place to filter both facts.
- **Separate `_Measures` table**: keeps the field list tidy and makes measures easy to find through display folders.
- **No calculated columns**: all logic is in measures, so the model stays small and refresh stays fast.
- **Short-text measures** (`Revenue Ringkas`, `Units Sold Ringkas`, `Revenue Peak Hour Label`): KPI cards need "Rp 12,6 M" and "19:00", which numeric format strings cannot produce reliably.

See [measures.md](measures.md) for every measure and [data_dictionary.md](data_dictionary.md) for every column.
