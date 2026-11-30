# Data quality and validation

## How the numbers are checked

[`scripts/validate_data.py`](../scripts/validate_data.py) recomputes the dashboard's headline figures directly from the CSV files with pandas, independently of Power BI. On the full dataset all 11 checks match the dashboard:

| Check | Value |
|---|---|
| Revenue | Rp 12,599,183,524 |
| Invoices | 349,196 |
| Invoice lines | 627,389 |
| Products sold | 2,972 |
| Stock In / Stock Out | 7,761,407 / 8,755,846 |
| Net stock movement | −994,439 |
| Suppliers | 133 |
| Purchase documents | 12,470 |
| Sold units in the stock ledger | 4,743,864 |
| Peak revenue hour | 19 |

```bash
pip install -r scripts/requirements.txt
python scripts/validate_data.py --data path/to/full/data
```

## Cleaning rules

- **Test rows removed.** 656 rows with `TransactionGroup = "Test Entry"` (6–10 July 2023, 328 units in and 328 out) are removed in Power Query.
- **Blank suppliers are not counted.** Only purchase rows carry a supplier. The supplier count is 133; an earlier version showed 134 because the empty value was counted as a supplier.
- **Missing master data gets a label.** `-` in `Category`, `DrugClass` and `Manufacturer` becomes *Tanpa Kategori*, *Non-Golongan* and *Tanpa Pabrik*, so the values show up in charts instead of looking like errors.

## Known limitations

1. **Category is missing for many products.** 1,657 of 4,067 products (40.7%) have no category, and they account for **22.4% of revenue (about Rp 2.8 bn)**. Category analysis is therefore indicative. The dashboard says so next to the category visuals.

2. **Units sold differ between sales and stock ledger by 2.3%.**
   Sales table: 4,638,081 units. Stock ledger (sales movements): 4,743,864 units. Gap: 105,783 units. It is fully explained by two effects:
   - On **6,701** invoice × drug combinations the stock ledger records a larger quantity (+109,882 units). In **6,694** of them the unit differs: sales are recorded in the selling unit (for example *Box* or *Dus*), the ledger in the smallest unit (for example *Tab* or *Strip*).
   - **3,728** invoice × drug combinations (4,099 units) have no stock-ledger record.
   
   Net: 109,882 − 4,099 = 105,783. `Units Sold` adds up different units, so treat it as a rough volume indicator and use revenue for comparisons.

3. **Days of Cover is approximate.** Stock is counted in stock units and the selling rate in selling units (see the previous point). The result is accurate enough to flag drugs that are about to run out, not for exact reorder quantities.

4. **A stock balance of 0 is real, not a gap.** Of the 470 drugs that sell at least 1 unit per day in the last 90 days, 92 have under 7 days of cover and 38 have a recorded stock of 0. For 30 of those 38 the stock reached zero within the last 30 days of data, after normal purchases, and sales stopped afterwards.

5. **Net stock movement is dominated by stock-opname.** The −994,439 net movement is mostly (−858,801 units, 86%) physical-count corrections, not a shortage of purchases. Transfers (*Mutasi*) net to almost zero (2,732,287 in vs 2,732,587 out).

6. **Anonymisation.** Suppliers and cashiers are replaced by codes. Product names, dates and amounts are real, and there is no customer information.

7. **Fixed analysis window.** The data ends on 31 December 2025. The 90-day window of the stock table is a fixed date filter that has to be moved when new data is loaded.
