"""Recompute the dashboard's headline numbers straight from the CSV files.

Usage:
    python scripts/validate_data.py --data data/sample      # any folder with the 4 CSVs
    python scripts/validate_data.py --data path/to/full/data  # also checks the published figures

The full dataset is detected automatically (by row count) and compared with the numbers shown
in the dashboard; the sample dataset is only profiled.
"""
import argparse, sys
import pandas as pd

EXPECTED_FULL = {  # values shown in the dashboard (full 2023-2025 dataset)
    "Revenue (IDR)": 12_599_183_524,
    "Invoices": 349_196,
    "Line items": 627_389,
    "Active products sold": 2_972,
    "Stock In (excl. Test Entry)": 7_761_407,
    "Stock Out (excl. Test Entry)": 8_755_846,
    "Net stock movement": -994_439,
    "Suppliers": 133,
    "Purchase documents": 12_470,
    "Sold units (stock ledger)": 4_743_864,
    "Peak revenue hour": 19,
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/sample", help="folder containing the four CSV files")
    a = ap.parse_args()
    d = a.data.rstrip("/\\") + "/"
    sales = pd.read_csv(d + "fact_sales.csv")
    stock = pd.read_csv(d + "fact_stock.csv")
    prod = pd.read_csv(d + "dim_product.csv")
    stock = stock[stock.TransactionGroup != "Test Entry"]          # same rule as the Power Query step

    by_hour = sales.groupby("Hour").TotalPrice.sum()
    got = {
        "Revenue (IDR)": int(sales.TotalPrice.sum()),
        "Invoices": int(sales.InvoiceNumber.nunique()),
        "Line items": int(len(sales)),
        "Active products sold": int(sales.DrugCode.nunique()),
        "Stock In (excl. Test Entry)": int(stock.StockIn.sum()),
        "Stock Out (excl. Test Entry)": int(stock.StockOut.sum()),
        "Net stock movement": int(stock.StockIn.sum() - stock.StockOut.sum()),
        "Suppliers": int(stock.SupplierName.dropna().replace("", pd.NA).dropna().nunique()),
        "Purchase documents": int(stock[stock.TransactionGroup == "Pembelian"].DocumentNumber.nunique()),
        "Sold units (stock ledger)": int(stock[stock.TransactionGroup == "Penjualan"].StockOut.sum()),
        "Peak revenue hour": int(by_hour.idxmax()),
    }
    full = got["Line items"] == EXPECTED_FULL["Line items"]
    print(f"Dataset: {a.data}  ({'FULL dataset detected' if full else 'sample / partial dataset'})\n")
    ok = True
    for k, v in got.items():
        if full:
            exp = EXPECTED_FULL[k]; flag = "OK " if v == exp else "FAIL"
            ok &= v == exp
            print(f"[{flag}] {k:<32}{v:>16,}   (dashboard: {exp:,})")
        else:
            print(f"       {k:<32}{v:>16,}")

    # extra reconciliation: sales table vs stock ledger (see docs/data_quality.md)
    s = sales.groupby(["InvoiceNumber", "DrugCode"]).agg(q=("Quantity", "sum"), u=("Unit", "first")).reset_index()
    k = (stock[stock.TransactionGroup == "Penjualan"].groupby(["DocumentNumber", "DrugCode"])
         .agg(st=("StockOut", "sum"), su=("Unit", "first")).reset_index())
    m = s.merge(k, left_on=["InvoiceNumber", "DrugCode"], right_on=["DocumentNumber", "DrugCode"], how="left", indicator=True)
    both = m[m._merge == "both"]; diff = both[(both.q - both.st).abs() > 1e-6]
    print("\nReconciliation, sales vs stock ledger")
    print(f"  Units sold (sales table)            {sales.Quantity.sum():>14,.0f}")
    print(f"  Sold units (stock ledger)           {got['Sold units (stock ledger)']:>14,}")
    print(f"  Invoice x drug rows with different quantity: {len(diff):,} "
          f"(different unit in ledger: {(diff.u != diff.su).sum():,}; net {diff.st.sub(diff.q).sum():+,.0f} units)")
    print(f"  Invoice x drug rows missing in ledger:       {(m._merge == 'left_only').sum():,} "
          f"({m[m._merge == 'left_only'].q.sum():,.0f} units)")

    uncategorised = prod.Category.eq("-").mean()
    rev = sales.merge(prod[["DrugCode", "Category"]], on="DrugCode", how="left")
    share = rev[rev.Category.eq("-")].TotalPrice.sum() / rev.TotalPrice.sum()
    print(f"\nProducts without category: {uncategorised:.1%} of product master, {share:.1%} of revenue")
    if full and not ok:
        sys.exit("\nSome figures do not match the dashboard.")

if __name__ == "__main__":
    main()
