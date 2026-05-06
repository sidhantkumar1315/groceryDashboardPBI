"""
Downloads real Canadian food CPI data from Statistics Canada (Table 18-10-0004-01)
and prepares it for the Power BI Grocery Price Inflation Dashboard.

Data source: Statistics Canada, Table 18-10-0004-01
Consumer Price Index, monthly, not seasonally adjusted
https://www150.statcan.gc.ca/t1/tbl1/en/dtbl/18-10-0004-01
"""

import os
import io
import zipfile
import requests
import pandas as pd
import numpy as np

OUT_DIR = os.path.join(os.path.dirname(__file__), "grocery_data")
os.makedirs(OUT_DIR, exist_ok=True)

# ── 1. Download Stats Canada CPI Table 18-10-0004-01 ─────────────────────────
print("Downloading Statistics Canada CPI data...")
URL = "https://www150.statcan.gc.ca/n1/tbl/csv/18100004-eng.zip"
resp = requests.get(URL, timeout=60)
resp.raise_for_status()

with zipfile.ZipFile(io.BytesIO(resp.content)) as z:
    csv_name = [f for f in z.namelist() if f.endswith(".csv") and "Meta" not in f][0]
    with z.open(csv_name) as f:
        raw = pd.read_csv(f)

print(f"Downloaded {len(raw):,} rows. Columns: {list(raw.columns)}")

# ── 2. Filter for food categories and clean ───────────────────────────────────
# Relevant food CPI categories in the Stats Canada table
FOOD_CATEGORIES = [
    "Food",
    "Food purchased from stores",
    "Meat",
    "Dairy products and eggs",
    "Bakery and cereal products",
    "Fruit, fruit preparations and nuts",
    "Vegetables and vegetable preparations",
    "Other food products and non-alcoholic beverages",
    "Food purchased from restaurants",
]

PROVINCES = [
    "Canada", "Ontario", "Quebec", "British Columbia", "Alberta",
    "Manitoba", "Saskatchewan", "Nova Scotia", "New Brunswick",
    "Newfoundland and Labrador", "Prince Edward Island"
]

# Stats Canada column names
prod_col = [c for c in raw.columns if "product" in c.lower() or "Products" in c][0]
geo_col  = [c for c in raw.columns if "geo" in c.lower() or "GEO" in c][0]
date_col = [c for c in raw.columns if "REF_DATE" in c or "ref_date" in c.lower()][0]
val_col  = [c for c in raw.columns if "VALUE" in c or "value" in c.lower()][0]

print(f"Using columns: date={date_col}, geo={geo_col}, product={prod_col}, value={val_col}")

df = raw[[date_col, geo_col, prod_col, val_col]].copy()
df.columns = ["Date", "Province", "Category", "CPI_Index"]

# Filter
df = df[df["Category"].isin(FOOD_CATEGORIES)]
df = df[df["Province"].isin(PROVINCES)]
df = df[df["CPI_Index"].notna()]

# Parse date
df["Date"] = pd.to_datetime(df["Date"])
df = df[df["Date"] >= "2019-01-01"]
df["Year"]    = df["Date"].dt.year
df["Month"]   = df["Date"].dt.strftime("%b")
df["Quarter"] = "Q" + df["Date"].dt.quarter.astype(str)

# YoY change
df = df.sort_values(["Province", "Category", "Date"])
df["YoY_Change_Pct"] = (
    df.groupby(["Province", "Category"])["CPI_Index"]
    .pct_change(periods=12) * 100
).round(2)

# Base index relative to Jan 2019 (=100) per category+province
base = df[df["Date"] == "2019-01-01"][["Province","Category","CPI_Index"]].copy()
base.columns = ["Province","Category","Base_CPI"]
df = df.merge(base, on=["Province","Category"], how="left")
df["Inflation_Since_2019"] = ((df["CPI_Index"] / df["Base_CPI"]) * 100 - 100).round(2)

print(f"Filtered dataset: {len(df):,} rows")
print(f"Date range: {df['Date'].min().date()} → {df['Date'].max().date()}")
print(f"Categories: {df['Category'].unique().tolist()}")

# ── 3. National trend table (Canada-level, all food categories) ──────────────
national = df[df["Province"] == "Canada"].copy()
national["Date_Str"] = national["Date"].dt.strftime("%Y-%m-01")

# ── 4. Provincial comparison (Food purchased from stores only) ───────────────
provincial = df[
    (df["Category"] == "Food purchased from stores") &
    (df["Province"] != "Canada")
].copy()
provincial["Date_Str"] = provincial["Date"].dt.strftime("%Y-%m-01")
provincial["Province_Short"] = provincial["Province"].str.replace(
    "Newfoundland and Labrador", "Newfoundland").str.replace(
    "Prince Edward Island", "PEI").str.replace(
    "British Columbia", "BC")

# ── 5. Category breakdown — peak inflation year per category ─────────────────
category_summary = (
    national[national["Category"] != "Food"]
    .groupby(["Category", "Year"])["YoY_Change_Pct"]
    .mean()
    .reset_index()
    .dropna()
)
category_summary.columns = ["Category", "Year", "Avg_YoY_Change_Pct"]
category_summary["Avg_YoY_Change_Pct"] = category_summary["Avg_YoY_Change_Pct"].round(2)

# ── 6. KPI summary ────────────────────────────────────────────────────────────
latest_date = national["Date"].max()
latest = national[national["Date"] == latest_date]
earliest = national[national["Date"] == national["Date"].min()]

overall_latest  = latest[latest["Category"] == "Food"]["CPI_Index"].values
overall_base    = earliest[earliest["Category"] == "Food"]["CPI_Index"].values
total_inflation = round(float(overall_latest[0] / overall_base[0] - 1) * 100, 1) if len(overall_latest) else "N/A"

worst_cat = (
    latest[latest["Category"] != "Food"]
    .sort_values("CPI_Index", ascending=False)
    .iloc[0]["Category"] if len(latest) > 0 else "N/A"
)

peak_yoy = national.dropna(subset=["YoY_Change_Pct"])
peak_month = peak_yoy.loc[peak_yoy["YoY_Change_Pct"].idxmax()][["Date","Category","YoY_Change_Pct"]]

kpi_df = pd.DataFrame([
    {"Metric": "Total Food Inflation (2019→latest)",   "Value": f"{total_inflation}%"},
    {"Metric": "Most Inflated Category (latest)",      "Value": worst_cat},
    {"Metric": "Peak Monthly YoY Inflation",           "Value": f"{peak_month['YoY_Change_Pct']:.1f}% ({peak_month['Date'].strftime('%b %Y')})"},
    {"Metric": "Data Source",                          "Value": "Statistics Canada, Table 18-10-0004-01"},
    {"Metric": "Last Updated",                         "Value": str(latest_date.date())},
])

print(f"\nKey stats:")
print(f"  Total food inflation: {total_inflation}%")
print(f"  Most inflated category: {worst_cat}")
print(f"  Peak inflation: {peak_month['YoY_Change_Pct']:.1f}% in {peak_month['Date'].strftime('%b %Y')} ({peak_month['Category']})")

# ── 7. Save Excel workbook ────────────────────────────────────────────────────
out_path = os.path.join(OUT_DIR, "canada_grocery_inflation.xlsx")
with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
    national[["Date_Str","Year","Quarter","Month","Category",
              "CPI_Index","YoY_Change_Pct","Inflation_Since_2019"]].to_excel(
        writer, sheet_name="NationalTrends", index=False)
    provincial[["Date_Str","Year","Quarter","Month","Province",
                "Province_Short","CPI_Index","YoY_Change_Pct","Inflation_Since_2019"]].to_excel(
        writer, sheet_name="ProvincialData", index=False)
    category_summary.to_excel(writer, sheet_name="CategorySummary", index=False)
    kpi_df.to_excel(writer,           sheet_name="KPISummary",       index=False)

print(f"\nSaved: {out_path}")
print("Sheets: NationalTrends, ProvincialData, CategorySummary, KPISummary")
