# Data dictionary

Period covered: **2 January 2023 – 31 December 2025**. Amounts are in Indonesian rupiah (IDR). Staff and suppliers are anonymised (`Kasir 01`, `Supplier 001`, ...); there is no customer data.

## fact_sales (627,389 rows)

| Column | Type | Description |
|---|---|---|
| `Date` | date | Transaction date |
| `Hour` | int | Hour of the transaction (observed 7–22) |
| `InvoiceNumber` | text | Invoice ID, pattern `PJ` + `yymmdd` + 4-digit sequence (e.g. `PJ2301020001`) |
| `ShiftPeriod` | text | Cashier shift: `PAGI` (morning) or `SORE` (afternoon/evening). Shifts are assigned per cashier, not by clock hour, so both appear across hours 7–22 |
| `CashierID` | text | Anonymised cashier code (10 cashiers) |
| `DrugCode` | text | Product code, links to `dim_product` |
| `Quantity` | decimal | Quantity sold, in the selling `Unit` |
| `Unit` | text | Selling unit (20 values, e.g. Tab, Pcs, Strip, Fls, Box) |
| `PriceTier` | int | Price level applied. 99.999% of lines use tier 1 |
| `UnitPrice` | int | Price per selling unit |
| `DiscountAmount` | int | Discount on the line |
| `ServiceFee` | int | Service fee on the line (361 lines) |
| `PackagingFee` | int | Packaging fee on the line (3,798 lines) |
| `PaymentType` | text | `TUNAI` (cash), `KARTU` (card) or `KREDIT` (credit, 5 lines) |
| `TotalPrice` | int | Line total = `Quantity × UnitPrice − DiscountAmount + ServiceFee + PackagingFee` (holds for 99.98% of lines) |

## fact_stock (775,560 raw rows, 774,904 after removing test entries)

| Column | Type | Description |
|---|---|---|
| `Date`, `Hour` | date, int | Date and hour of the movement |
| `DocumentNumber` | text | Source document. For sales it equals the `InvoiceNumber` |
| `TransactionGroup` | text | Movement type, see below |
| `SupplierName` | text | Anonymised supplier code; filled only for purchase rows |
| `DrugCode` | text | Product code, links to `dim_product` |
| `StockIn`, `StockOut` | int | Units received / issued, in the stock `Unit` |
| `RemainingStock` | int | Stock balance after this movement |
| `Unit` | text | Stock unit (18 values, usually the smallest unit such as Tab or Pcs) |
| `RowId` | int | Added in Power Query: 1-based position in file order |

| TransactionGroup | Rows | Meaning |
|---|---|---|
| Penjualan | 633,198 | Sales |
| Mutasi | 67,985 | Stock transfer (in and out net to about zero) |
| Pembelian | 46,655 | Purchases from suppliers |
| Stokopname | 19,561 | Physical stock-count corrections |
| Import Stokopname | 3,576 | Imported stock-count corrections |
| Import Data Obat | 2,368 | Data-import records (no quantity change) |
| Retur | 786 | Returns |
| Tambah Master Obat | 775 | New drug added to the master list (no quantity change) |
| Test Entry | 656 | Test rows (6–10 July 2023, 328 units in and 328 out). **Removed** |

## dim_product (4,067 rows)

| Column | Description |
|---|---|
| `DrugCode` | Unique product code |
| `DrugName` | Product name |
| `Category` | Patent, OTC, Generik, Herbal, Susu, Kosmetik, Jasa (services). Missing values (`-`, 1,657 products) become *Tanpa Kategori* |
| `DrugClass` | Drug class. Missing (`-`) becomes *Non-Golongan* |
| `Manufacturer` | Manufacturer (78 values). Missing (`-`) becomes *Tanpa Pabrik* |
| `DrugType` | `NON KONSINYASI` (owned stock) or `KONSINYASI` (consignment) |
| `BaseUnit` | Smallest unit of the product (18 values) |

## dim_date (1,096 rows)

| Column | Description |
|---|---|
| `Date` | Calendar date (key) |
| `Year`, `Quarter` | Year and quarter (Q1–Q4) |
| `MonthNum`, `Month`, `YearMonth` | Month number, short name, and `yyyy-mm` label |
| `DayOfWeekNum`, `DayOfWeek` | Day of week (1 = Monday ... 7 = Sunday) and name |
| `WeekNum` | Week number |
| `IsWeekend` | 1 for Saturday and Sunday |
