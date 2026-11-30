# Measures catalogue

All measures live in the disconnected table `_Measures` and are grouped into display folders. There are **40 measures**. The DAX below is generated from the TMDL source (`powerbi/Apotek.SemanticModel/definition/tables/_Measures.tmdl`).

Display folders: *Kontribusi* = contribution (share and ranking), *Pola Waktu* = time patterns. Names ending in *Ringkas* and *Label* return text for KPI cards. The Indonesian wording in a few names (*Tahun Terakhir*, *Pabrik Dikenal*, *Ringkas*) is kept because it matches the labels on the dashboard.

## Index

| Folder | Measures |
|---|---|
| 1 Sales | `Revenue`, `Invoices`, `Line Items`, `Units Sold`, `Avg Basket Value`, `Items per Invoice`, `Total Discount`, `Discount %`, `Service Fees`, `Active Products Sold`, `Revenue Ringkas`, `Units Sold Ringkas` |
| 2 Time Intelligence | `Revenue PY`, `Revenue YoY %`, `Revenue YoY % (Tahun Terakhir)`, `Revenue MoM %`, `Revenue YTD`, `Revenue 3M Moving Avg` |
| 3 Kontribusi | `Revenue % of Total`, `Product Rank`, `Cumulative % (Pareto)`, `Products for 80% Revenue`, `Revenue Pabrik Dikenal`, `Manufacturer Rank` |
| 4 Stock | `Stock In`, `Stock Out`, `Net Stock Movement`, `Purchased Units`, `Sold Units (Stock)`, `Stock Opname Adjustment`, `Return Units`, `Suppliers`, `Purchase Docs`, `Supplier Rank`, `Latest Stock`, `Avg Daily Units`, `Days of Cover` |
| 5 Pola Waktu | `Revenue Peak Hour`, `Weekend Revenue Share`, `Revenue Peak Hour Label` |

## 1 Sales

### Revenue

Total sales value in IDR (sum of line `TotalPrice`).  
Format: `Rp #,0`

```dax
Revenue =
SUM ( fact_sales[TotalPrice] )
```

### Invoices

Number of distinct invoices.  
Format: `#,0`

```dax
Invoices =
DISTINCTCOUNT ( fact_sales[InvoiceNumber] )
```

### Line Items

Number of invoice lines (drug × invoice).  
Format: `#,0`

```dax
Line Items =
COUNTROWS ( fact_sales )
```

### Units Sold

Total quantity sold. Summed across selling units (Tab, Strip, Box, ...), so it is a rough volume indicator.  
Format: `#,0`

```dax
Units Sold =
SUM ( fact_sales[Quantity] )
```

### Avg Basket Value

Average revenue per invoice.  
Format: `Rp #,0`

```dax
Avg Basket Value =
DIVIDE ( [Revenue], [Invoices] )
```

### Items per Invoice

Average number of lines per invoice.  
Format: `0.00`

```dax
Items per Invoice =
DIVIDE ( [Line Items], [Invoices] )
```

### Total Discount

Sum of line discounts in IDR.  
Format: `Rp #,0`

```dax
Total Discount =
SUM ( fact_sales[DiscountAmount] )
```

### Discount %

Discount as a share of gross sales (revenue + discount).  
Format: `0.0%;-0.0%;0.0%`

```dax
Discount % =
DIVIDE ( [Total Discount], [Revenue] + [Total Discount] )
```

### Service Fees

Service fees plus packaging fees.  
Format: `Rp #,0`

```dax
Service Fees =
SUM ( fact_sales[ServiceFee] ) + SUM ( fact_sales[PackagingFee] )
```

### Active Products Sold

Number of distinct products with at least one sale (shown as "Jumlah SKU terjual").  
Format: `#,0`

```dax
Active Products Sold =
DISTINCTCOUNT ( fact_sales[DrugCode] )
```

### Revenue Ringkas

Revenue as short text ("Rp 12,6 M", "Rp 850,0 jt") for KPI cards.  
Format: `text`

```dax
Revenue Ringkas =
VAR V = [Revenue]
RETURN
    IF (
        NOT ISBLANK ( V ),
        IF (
            ABS ( V ) >= 1000000000,
            "Rp " & FORMAT ( V / 1000000000, "#,0.0", "id-ID" ) & " M",
            IF (
                ABS ( V ) >= 1000000,
                "Rp " & FORMAT ( V / 1000000, "#,0.0", "id-ID" ) & " jt",
                "Rp " & FORMAT ( V, "#,0", "id-ID" )
            )
        )
    )
```

### Units Sold Ringkas

Units sold as short text ("4,6 jt") for KPI cards.  
Format: `text`

```dax
Units Sold Ringkas =
VAR V = [Units Sold]
RETURN
    IF (
        NOT ISBLANK ( V ),
        IF (
            ABS ( V ) >= 1000000,
            FORMAT ( V / 1000000, "#,0.0", "id-ID" ) & " jt",
            FORMAT ( V, "#,0", "id-ID" )
        )
    )
```


## 2 Time Intelligence

### Revenue PY

Revenue for the same period one year earlier.  
Format: `Rp #,0`

```dax
Revenue PY =
CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[Date] ) )
```

### Revenue YoY %

Year-over-year growth when `Year` is in scope. At total level (no year in scope) it returns the compound annual growth rate (CAGR) between the first and last year in the filter.  
Format: `0.0%;-0.0%;0.0%`

```dax
Revenue YoY % =
IF (
    ISINSCOPE ( dim_date[Year] ),
    DIVIDE ( [Revenue] - [Revenue PY], [Revenue PY] ),
    VAR Y1 = MIN ( dim_date[Year] )
    VAR Y2 = MAX ( dim_date[Year] )
    VAR R1 = CALCULATE ( [Revenue], dim_date[Year] = Y1 )
    VAR R2 = CALCULATE ( [Revenue], dim_date[Year] = Y2 )
    RETURN
        IF ( Y2 > Y1 && R1 > 0 && R2 > 0, ( R2 / R1 ) ^ ( 1 / ( Y2 - Y1 ) ) - 1 )
)
```

### Revenue YoY % (Tahun Terakhir)

YoY growth of the latest year in the filter versus the year before it (KPI card on page 1).  
Format: `0.0%;-0.0%;0.0%`

```dax
Revenue YoY % (Tahun Terakhir) =
VAR Y = MAX ( dim_date[Year] )
VAR Cur = CALCULATE ( [Revenue], dim_date[Year] = Y )
VAR Prev = CALCULATE ( [Revenue], dim_date[Year] = Y - 1 )
RETURN DIVIDE ( Cur - Prev, Prev )
```

### Revenue MoM %

Month-over-month growth.  
Format: `0.0%;-0.0%;0.0%`

```dax
Revenue MoM % =
VAR Prev = CALCULATE ( [Revenue], DATEADD ( dim_date[Date], -1, MONTH ) )
RETURN DIVIDE ( [Revenue] - Prev, Prev )
```

### Revenue YTD

Year-to-date revenue.  
Format: `Rp #,0`

```dax
Revenue YTD =
TOTALYTD ( [Revenue], dim_date[Date] )
```

### Revenue 3M Moving Avg

Average monthly revenue over the trailing three months; blank until a full window exists.  
Format: `Rp #,0`

```dax
Revenue 3M Moving Avg =
VAR LastDay = MAX ( dim_date[Date] )
VAR WinStart = EOMONTH ( LastDay, -3 ) + 1
VAR FirstDay = CALCULATE ( MIN ( dim_date[Date] ), ALL ( dim_date ) )
RETURN
    IF (
        WinStart < FirstDay,
        BLANK (),
        DIVIDE ( CALCULATE ( [Revenue], DATESINPERIOD ( dim_date[Date], LastDay, -3, MONTH ) ), 3 )
    )
```


## 3 Kontribusi

### Revenue % of Total

Share of revenue against all products, ignoring product filters.  
Format: `0.00%`

```dax
Revenue % of Total =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )
```

### Product Rank

Dense rank of each product by revenue within the current selection (used for Top N filters).  
Format: `0`

```dax
Product Rank =
RANKX ( ALLSELECTED ( dim_product[DrugName] ), [Revenue],, DESC, Dense )
```

### Cumulative % (Pareto)

Running share of revenue up to this product, ordering products by revenue (descending).  
Format: `0.0%;-0.0%;0.0%`

```dax
Cumulative % (Pareto) =
VAR Cur = [Revenue]
VAR T = ADDCOLUMNS ( ALLSELECTED ( dim_product[DrugName] ), "@r", [Revenue] )
VAR Run = SUMX ( FILTER ( T, [@r] >= Cur ), [@r] )
RETURN DIVIDE ( Run, SUMX ( T, [@r] ) )
```

### Products for 80% Revenue

Number of top products needed to reach 80% of revenue.  
Format: `#,0`

```dax
Products for 80% Revenue =
VAR T = FILTER ( ADDCOLUMNS ( ALLSELECTED ( dim_product[DrugName] ), "@r", [Revenue] ), [@r] > 0 )
VAR Tot = SUMX ( T, [@r] )
RETURN
    COUNTROWS (
        FILTER (
            T,
            VAR Cur = [@r]
            RETURN DIVIDE ( SUMX ( FILTER ( T, [@r] > Cur ), [@r] ), Tot ) < 0.8
        )
    )
```

### Revenue Pabrik Dikenal

Revenue excluding products whose manufacturer is unknown ("Tanpa Pabrik").  
Format: `Rp #,0`

```dax
Revenue Pabrik Dikenal =
CALCULATE ( [Revenue], KEEPFILTERS ( dim_product[Manufacturer] <> "Tanpa Pabrik" ) )
```

### Manufacturer Rank

Dense rank of manufacturers by known-manufacturer revenue (used for the Top N filter).  
Format: `0`

```dax
Manufacturer Rank =
RANKX ( ALLSELECTED ( dim_product[Manufacturer] ), [Revenue Pabrik Dikenal],, DESC, Dense )
```


## 4 Stock

### Stock In

Units received in the stock ledger.  
Format: `#,0`

```dax
Stock In =
SUM ( fact_stock[StockIn] )
```

### Stock Out

Units issued in the stock ledger (sales, transfers, stock-opname corrections, ...).  
Format: `#,0`

```dax
Stock Out =
SUM ( fact_stock[StockOut] )
```

### Net Stock Movement

Stock In minus Stock Out.  
Format: `#,0`

```dax
Net Stock Movement =
[Stock In] - [Stock Out]
```

### Purchased Units

Stock In from purchase documents (`TransactionGroup` = Pembelian).  
Format: `#,0`

```dax
Purchased Units =
CALCULATE ( [Stock In], fact_stock[TransactionGroup] = "Pembelian" )
```

### Sold Units (Stock)

Stock Out from sales (`TransactionGroup` = Penjualan).  
Format: `#,0`

```dax
Sold Units (Stock) =
CALCULATE ( [Stock Out], fact_stock[TransactionGroup] = "Penjualan" )
```

### Stock Opname Adjustment

Net movement caused by stock-opname (physical count) corrections.  
Format: `#,0`

```dax
Stock Opname Adjustment =
CALCULATE ( [Net Stock Movement], fact_stock[TransactionGroup] IN { "Stokopname", "Import Stokopname" } )
```

### Return Units

Units moved by return documents (Retur), in plus out.  
Format: `#,0`

```dax
Return Units =
CALCULATE ( [Stock Out] + [Stock In], fact_stock[TransactionGroup] = "Retur" )
```

### Suppliers

Number of distinct suppliers (blank supplier names excluded).  
Format: `#,0`

```dax
Suppliers =
CALCULATE ( DISTINCTCOUNT ( fact_stock[SupplierName] ), fact_stock[SupplierName] <> "" )
```

### Purchase Docs

Number of distinct purchase documents.  
Format: `#,0`

```dax
Purchase Docs =
CALCULATE ( DISTINCTCOUNT ( fact_stock[DocumentNumber] ), fact_stock[TransactionGroup] = "Pembelian" )
```

### Supplier Rank

Dense rank of suppliers by purchased units (used for the Top 10 supplier filter).  
Format: `0`

```dax
Supplier Rank =
RANKX ( ALLSELECTED ( fact_stock[SupplierName] ), [Purchased Units],, DESC, Dense )
```

### Latest Stock

Remaining stock after the last stock transaction in the filter, per drug. Blank above drug level.  
Format: `#,0`

```dax
Latest Stock =
IF (
    ISINSCOPE ( dim_product[DrugName] ),
    VAR LastRow = MAX ( fact_stock[RowId] )
    RETURN
        IF ( NOT ISBLANK ( LastRow ), CALCULATE ( MAX ( fact_stock[RemainingStock] ), fact_stock[RowId] = LastRow ) )
)
```

### Avg Daily Units

Units sold divided by the number of distinct days in the filter.  
Format: `#,0.00`

```dax
Avg Daily Units =
DIVIDE ( [Units Sold], DISTINCTCOUNT ( dim_date[Date] ) )
```

### Days of Cover

Latest Stock ÷ Avg Daily Units: how many days the current stock will last at the recent selling rate.  
Format: `#,0.0`

```dax
Days of Cover =
DIVIDE ( [Latest Stock], [Avg Daily Units] )
```


## 5 Pola Waktu

### Revenue Peak Hour

Hour of day with the highest revenue.  
Format: `0`

```dax
Revenue Peak Hour =
VAR T = ADDCOLUMNS ( VALUES ( fact_sales[Hour] ), "@r", [Revenue] )
RETURN MAXX ( TOPN ( 1, T, [@r] ), fact_sales[Hour] )
```

### Weekend Revenue Share

Share of revenue earned on weekends.  
Format: `0.0%;-0.0%;0.0%`

```dax
Weekend Revenue Share =
DIVIDE ( CALCULATE ( [Revenue], dim_date[IsWeekend] = 1 ), [Revenue] )
```

### Revenue Peak Hour Label

Peak hour as text, e.g. "19:00" (a numeric format string cannot render hh:00 correctly).  
Format: `text`

```dax
Revenue Peak Hour Label =
FORMAT ( [Revenue Peak Hour], "00" ) & ":00"
```
