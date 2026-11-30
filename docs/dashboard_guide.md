# Dashboard guide

Four report pages on a 1280 × 720 (16:9) canvas, using the custom theme `powerbi/theme_apotek.json` ("Apotek Hijau": teal `#0F766E`, amber `#F59E0B`). A static export is in [`exports/Apotek_Dashboard.pdf`](../exports/Apotek_Dashboard.pdf) and page images are in [`images/dashboard`](../images/dashboard).

## Page 1 – Executive Overview

![Executive Overview](../images/dashboard/01_executive_overview.png)

- **Slicers**: Year (2023 / 2024 / 2025), Quarter, Category, ShiftPeriod
- **KPI cards**: Revenue, Invoices, Avg Basket Value, Units Sold, number of SKUs sold, Revenue YoY % of the latest year
- **Revenue per month**: line chart with prior-year revenue and a 3-month moving average
- **Revenue per category**: column chart (a note explains that "Tanpa Kategori" ≈ 22% of revenue because the category is empty in the source data)
- **Top 10 products**: table with revenue and share of total revenue
- **Payment method**: donut chart (cash vs card)

## Page 2 – Products & Pareto

![Products & Pareto](../images/dashboard/02_products_pareto.png)

- **Slicers**: Category, Manufacturer, DrugClass
- **KPI cards**: SKUs sold, products needed for 80% of revenue, total revenue
- **Pareto chart**: Top 10 products as columns with the cumulative revenue share as a line on a secondary 0–100% axis
- **Top 9 manufacturers**: revenue per manufacturer, excluding products without a manufacturer
- **Category × Year matrix**: revenue and YoY % per year. In the Total column, YoY % shows the compound annual growth rate (CAGR)
- **Units vs revenue**: scatter plot with one point per product

## Page 3 – Time Patterns & Operations

![Time Patterns & Operations](../images/dashboard/03_time_patterns_operations.png)

- **Slicers**: Year, DayOfWeek, ShiftPeriod
- **KPI cards**: peak revenue hour (19:00), weekend share of revenue, items per invoice
- **Revenue per shift** and **revenue per cashier** (all 10 cashiers)
- **Invoices by weekday × hour**: matrix with a colour scale, so the busy hours stand out at a glance

## Page 4 – Stock & Procurement

![Stock & Procurement](../images/dashboard/04_stock_procurement.png)

- **Slicers**: Year, TransactionGroup, Category
- **KPI cards**: Stock In, Stock Out (total), Stock Out (sales only), Net Movement, purchase documents, suppliers
- **Stock In vs Stock Out per month**
- **Stock Out by transaction type**: only groups above 100K units are shown (sales, transfers, stock opname)
- **Top 10 suppliers** by units purchased
- **Stock per drug**: drugs that sell at least 1 unit per day over the last 90 days of data, sorted by days of cover (lowest first). Cells turn red when cover is under 7 days

## Design decisions

- **Top N without scrolling**: Top N lists use rank measures (`Product Rank`, `Manufacturer Rank`, `Supplier Rank`) as visual filters. Charts with many categories (cashiers, categories) are column charts, because horizontal bar charts need a fixed height per bar and hide categories behind a scrollbar.
- **Stock table window**: the stock table has a fixed date filter (3 Oct – 31 Dec 2025, the last 90 days of data), and the Year and TransactionGroup slicers are disconnected from it through *Edit interactions*. It always shows the current stock position, whatever the slicers say. If you load newer data, move this date filter.
- **Readable KPIs**: values such as "Rp 12,6 M" and "19:00" come from text measures, because plain number formats cannot show them correctly.
- **Consistent look**: one theme, one card style, a clear title on every visual with its unit in brackets (for example "Rp juta" or "ribu unit").
