<div align="center">

# 🛒 Canadian Grocery Price Inflation Dashboard

**An end-to-end data analytics project tracking real grocery price inflation across Canada using official Statistics Canada data — built for clarity, reproducibility, and impact.**

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Microsoft Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)](https://www.microsoft.com/en-ca/microsoft-365/excel)
[![Statistics Canada](https://img.shields.io/badge/Statistics%20Canada-CC0000?style=for-the-badge&logo=data:image/png;base64,&logoColor=white)](https://www.statcan.gc.ca/)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)]()

**Data:** Jan 2019 – March 2026 &nbsp;|&nbsp; **Coverage:** 10 Provinces · 8 Food Categories &nbsp;|&nbsp; **Source:** Statistics Canada Table 18-10-0004-01

</div>

---

## 📋 Table of Contents

- [📌 Problem Statement](#-problem-statement)
- [💡 Key Insights](#-key-insights)
- [📊 Dashboard Pages](#-dashboard-pages)
- [🗂️ Repository Structure](#️-repository-structure)
- [🗃️ Data Source](#️-data-source)
- [⚙️ How to Run the Python Script](#️-how-to-run-the-python-script)
- [▶️ How to Open the Dashboard](#️-how-to-open-the-dashboard)
- [🖼️ Screenshots](#️-screenshots)
- [🛠️ Tools & Technologies](#️-tools--technologies)

---

## 📌 Problem Statement

Since 2019, Canadian households have experienced persistent and significant grocery price increases — yet the full scale and distribution of this inflation is rarely presented in an accessible, data-driven format.

This project answers three core questions:

- **How much** have grocery prices risen nationally, and how has inflation evolved year over year?
- **Which provinces** have been hit hardest, and how does the regional burden compare?
- **Which food categories** are driving inflation, and are some stabilizing while others continue to rise?

**Data was sourced directly from Statistics Canada's public API**, processed with a reproducible Python script, and visualized in a 3-page interactive Power BI dashboard — making this project fully auditable from raw data to final insight.

---

## 💡 Key Insights

Real findings derived from Statistics Canada CPI microdata (Table 18-10-0004-01):

- 🔴 **35.5% total food inflation since January 2019** — the average Canadian grocery basket costs over a third more than it did six years ago.
- 📈 **Peak annual inflation hit 15.1% YoY in January 2023**, representing the steepest grocery price surge in decades, driven by post-pandemic supply chain stress and energy cost pass-throughs.
- 🥩 **Meat is the single most inflated category** across the entire study period, with cumulative price growth outpacing all other food segments.
- 🥔 **Prince Edward Island and Alberta have experienced the highest provincial inflation**, bearing disproportionately greater cost-of-living pressure than the national average.
- 🦞 **Nova Scotia ranks 4th highest** among provinces for total grocery price growth since 2019, despite lower media attention compared to western provinces.
- 📉 Annual inflation rates have moderated from the 2023 peak across most categories, but prices remain elevated — no meaningful reversion toward 2019 baselines has occurred.

---

## 📊 Dashboard Pages

### Page 1 — 🇨🇦 National Overview

A national-level summary of Canada's grocery price inflation trajectory from January 2019 through March 2026.

| Visual | Description |
|---|---|
| 📊 **3 KPI Cards** | Total inflation since 2019, peak YoY rate, most recent monthly change |
| 📈 **Line Chart** | CPI by food category over time — reveals diverging category trajectories |
| 📊 **Bar Chart** | Cumulative % price rise since 2019 ranked by food category |

---

### Page 2 — 🗺️ Provincial Breakdown

A regional comparison isolating which provinces face the greatest grocery price burden.

| Visual | Description |
|---|---|
| 📈 **Line Chart** | CPI trends over time by province — enables cross-provincial comparison |
| 📊 **Bar Chart** | Total % price rise since 2019 ranked by province — highlights PEI, Alberta, NS |

---

### Page 3 — 🥦 Category Deep Dive

An annual view of inflation by food category, enabling year-by-year pattern analysis.

| Visual | Description |
|---|---|
| 📊 **Grouped Bar Chart** | Annual inflation rate by category and year — shows which segments drove each spike |
| 🎚️ **Year Slicer** | Filter to any year from 2019–2026 to isolate annual dynamics |

---

## 🗂️ Repository Structure

```
canadian-grocery-inflation/
│
├── prepare_grocery_data.py              # Python script — fetches & processes Stats Canada API data
│
├── grocery_data/
│   └── canada_grocery_inflation.xlsx   # Processed Excel output (4 sheets)
│       ├── NationalTrends              # Monthly CPI by food category, national level
│       ├── ProvincialData              # Monthly CPI by province
│       ├── CategorySummary             # Cumulative % rise by category since Jan 2019
│       └── KPISummary                  # Summary KPIs (total inflation, peak rate, etc.)
│
├── canadian_grocery_price_inflation.pbix  # Power BI dashboard (requires Power BI Desktop)
│
└── README.md
```

---

## 🗃️ Data Source

| Field | Detail |
|---|---|
| **Source** | Statistics Canada |
| **Table** | [Table 18-10-0004-01 — Consumer Price Index, monthly, not seasonally adjusted](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401) |
| **Series** | Food purchased from stores (all sub-categories) |
| **Geography** | All 10 Canadian provinces |
| **Date Range** | January 2019 – March 2026 |
| **Frequency** | Monthly |
| **Access Method** | Statistics Canada REST API via `prepare_grocery_data.py` |
| **License** | [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/reference/licence) |

> Data is reproduced and distributed on an "as is" basis with the permission of Statistics Canada.

---

## ⚙️ How to Run the Python Script

The script `prepare_grocery_data.py` fetches data directly from the Statistics Canada API and outputs the Excel file used by the Power BI dashboard. No manual data downloads required.

### Prerequisites

```bash
pip install requests pandas openpyxl
```

### Run

```bash
python prepare_grocery_data.py
```

### What it does

1. Calls the Statistics Canada REST API for Table 18-10-0004-01
2. Filters to the relevant food sub-categories and all 10 provinces
3. Computes YoY inflation rates, cumulative change since Jan 2019, and KPI summaries
4. Outputs `grocery_data/canada_grocery_inflation.xlsx` with 4 structured sheets

> **Note:** If Statistics Canada updates their data, re-running the script will pull the latest figures automatically.

---

## ▶️ How to Open the Dashboard

### Requirements

- **Power BI Desktop** (free) — [Download here](https://powerbi.microsoft.com/en-us/desktop/)
- Windows OS (Power BI Desktop is Windows-only; Mac users can use a Windows VM)

### Steps

1. Clone or download this repository
2. Open **Power BI Desktop**
3. Go to `File → Open report → Browse` and select `canadian_grocery_price_inflation.pbix`
4. The data is already embedded — no reconnection needed
5. Use the slicers, filters, and drillthrough interactions on each page

> **To refresh with the latest data:** Re-run `prepare_grocery_data.py` first, then in Power BI Desktop click `Home → Refresh`.

---

## 🖼️ Screenshots

### 🇨🇦 Page 1 — National Overview
![National Overview](screenshots/national-overview.png)

---

### 🗺️ Page 2 — Provincial Breakdown
![Provincial Breakdown](screenshots/provincial-breakdown.png)

---

### 🥦 Page 3 — Category Deep Dive
![Category Deep Dive](screenshots/category-deep-dive.png)

---

## 🛠️ Tools & Technologies

| Tool | Role |
|---|---|
| **Python** (`requests`, `pandas`, `openpyxl`) | API data extraction, transformation, and Excel output |
| **Statistics Canada REST API** | Primary data source — real CPI microdata |
| **Microsoft Excel** | Structured data storage consumed by Power BI |
| **Power BI Desktop** | Data modeling, DAX measures, interactive dashboard |

**Power BI techniques applied:**
- DAX measures for YoY % change, cumulative index growth, rolling period comparisons
- Calculated columns for baseline normalization (Jan 2019 = 100)
- Interactive cross-filtering across all visuals
- Year slicer with dynamic grouped bar chart on Category Deep Dive page
- Conditional formatting to surface highest-inflation categories and provinces

---

<div align="center">

_If you found this useful, a ⭐ on the repo is appreciated._

**Built with Python · Power BI · Statistics Canada open data**

</div>
