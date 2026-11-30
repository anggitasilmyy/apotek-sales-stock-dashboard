# Apotek Sales & Stock Dashboard

**An end-to-end Power BI project that turns three years of pharmacy transactions into sales and inventory insight.**
349K invoices · Rp 12.6 bn revenue · 2,972 products sold · 2023–2025

![Stock & Procurement dashboard on a tablet](images/mockups/tablet_stock_procurement.png)

## Overview

A pharmacy keeps its sales and its stock movements in separate transaction logs. That makes it hard to see revenue trends, which products matter most, when the shop is busiest, and which fast-selling drugs are about to run out. This project models both logs in one **star schema** and presents them in a four-page interactive dashboard.

I built the data model, wrote the DAX measures, designed the report and checked every headline number against the raw data.

**Business questions the dashboard answers**

1. How are revenue, basket value and product categories developing year over year?
2. Which products and manufacturers drive revenue (Pareto analysis)?
3. When is the pharmacy busiest, by hour, weekday, shift and cashier?
4. How does stock flow in and out, who supplies it, and which drugs will run out soon?

## Dashboard pages

| Page | Focus | Preview |
|---|---|---|
| 1. Executive Overview | Revenue KPIs, monthly trend with prior year and moving average, categories, top products, payment methods | [image](images/dashboard/01_executive_overview.png) |
| 2. Products & Pareto | Pareto of the top products, manufacturers, category × year matrix with YoY / CAGR, units vs revenue | [image](images/dashboard/02_products_pareto.png) |
| 3. Time Patterns & Operations | Peak hour, weekend share, shifts, cashiers, weekday × hour heat matrix | [image](images/dashboard/03_time_patterns_operations.png) |
| 4. Stock & Procurement | Stock in vs out, stock-out by transaction type, top suppliers, drugs with the lowest days of cover | [image](images/dashboard/04_stock_procurement.png) |

![Products & Pareto](images/dashboard/02_products_pareto.png)
![Stock & Procurement](images/dashboard/04_stock_procurement.png)

A PDF export is available in [`exports/Apotek_Dashboard.pdf`](exports/Apotek_Dashboard.pdf). More detail per page is in the [dashboard guide](docs/dashboard_guide.md).

## Highlights from the data

- Revenue was **Rp 12.6 bn**: Rp 4.44 bn in 2023, Rp 4.00 bn in 2024 (−10.0%) and Rp 4.16 bn in 2025 (+4.0%).
- **698 of 2,972 products (about 23%) generate 80% of revenue.**
- Revenue peaks at **19:00**, Sunday is the busiest day (57,826 invoices) and weekends bring 30.8% of revenue.
- Of the drugs that sell at least 1 unit a day, **38 had a recorded stock of 0** at the end of 2025.
- Net stock movement was −994K units, and **86% of it comes from stock-opname (physical count) corrections**.

## Tech stack and skills

| Area | What I used |
|---|---|
| BI tool | Power BI Desktop, PBIP project format (TMDL + PBIR, version-control friendly) |
| Data modelling | Star schema, shared dimensions, date table, sort-by-column, disconnected measure table |
| DAX | 40 measures: time intelligence (YoY, CAGR, MoM, YTD, moving average), Pareto and ranking, stock cover, text measures for KPIs |
| ETL | Power Query (M) with a `BasePath` parameter, cleaning and labelling rules |
| Data validation | Python and pandas script that recomputes every headline figure from the CSV files |
| Report design | Custom theme, 16:9 layout, consistent KPI cards, titles with units, Top N filters without scrollbars |

## Data model

```mermaid
erDiagram
    dim_date    ||--o{ fact_sales : "Date"
    dim_date    ||--o{ fact_stock : "Date"
    dim_product ||--o{ fact_sales : "DrugCode"
    dim_product ||--o{ fact_stock : "DrugCode"
```

Two fact tables (`fact_sales`, `fact_stock`) share the dimensions `dim_date` and `dim_product`. Full details are in [docs/data_model.md](docs/data_model.md).

## Repository structure

```
apotek-sales-stock-dashboard/
├── powerbi/                    Power BI project (open Apotek.pbip)
│   ├── Apotek.pbip
│   ├── Apotek.Report/          report pages and visuals (PBIR)
│   ├── Apotek.SemanticModel/   tables, relationships, measures (TMDL)
│   └── theme_apotek.json       custom colour theme
├── data/
│   ├── sample/                 Q4 2025 slice of the data, enough to open and refresh the report
│   └── README.md               how to get the full dataset
├── docs/
│   ├── dashboard_guide.md      what each page shows and why
│   ├── data_model.md           schema, relationships, Power Query steps
│   ├── data_dictionary.md      every table and column
│   ├── measures.md             all 40 DAX measures
│   └── data_quality.md         validation results and known limitations
├── scripts/
│   ├── validate_data.py        recomputes headline numbers from the CSV files
│   └── requirements.txt
├── images/                     page screenshots and tablet mockup
└── exports/Apotek_Dashboard.pdf
```

## Getting started

You need **Power BI Desktop** on Windows. If it asks, enable the Power BI Project (.pbip), TMDL and PBIR options under *File → Options → Preview features*.

1. Clone or download this repository.
2. Choose your data:
   - **Quick look:** use `data/sample` (Q4 2025 only, about 8 MB).
   - **Full analysis:** download `apotek-data-full.zip` from the [Releases](../../releases) page and unzip it, for example to `data/full`.
3. Open `powerbi/Apotek.pbip`.
4. Go to *Home → Transform data → Edit parameters*, set `BasePath` to the folder with the four CSV files, and click OK.
5. Click **Refresh**.
6. Optional: *View → Themes → Browse for themes* and pick `powerbi/theme_apotek.json`.

With the sample, year-over-year visuals stay mostly empty because there is no previous year to compare with. Other numbers are valid for Q4 2025 only.

To check the data yourself:

```bash
pip install -r scripts/requirements.txt
python scripts/validate_data.py --data data/sample
```

## Data and privacy

The data comes from a real pharmacy and is shared for portfolio purposes. Suppliers and cashiers are replaced by codes (`Supplier 014`, `Kasir 02`) and the data contains no customer information. See [data/README.md](data/README.md) for details and usage terms.

## Data quality notes

Short version, details in [docs/data_quality.md](docs/data_quality.md):

- 22.4% of revenue belongs to products without a category, so category analysis is indicative.
- Units sold in the sales table and in the stock ledger differ by 2.3%, caused by different units of measure (selling unit vs smallest unit). The gap is fully reconciled.
- Test rows are removed, and every headline figure is reproducible with `scripts/validate_data.py`.

## Possible next steps

- Publish to the Power BI Service with scheduled refresh.
- Add purchase prices to analyse margin, not only revenue.
- Convert quantities to one base unit so that units and days of cover become exact.
- Forecast demand per drug to suggest reorder points.

## Documentation

[Dashboard guide](docs/dashboard_guide.md) · [Data model](docs/data_model.md) · [Data dictionary](docs/data_dictionary.md) · [Measures](docs/measures.md) · [Data quality](docs/data_quality.md) · [Bahasa Indonesia](README.id.md)

## Author

**Silmy Kaffa Anggita**
<!-- Add your links: LinkedIn · Portfolio · Email -->

## License

Code, model and documentation: [MIT License](LICENSE). The dataset has its own terms, see [data/README.md](data/README.md).
