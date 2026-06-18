# NC State Government Budget Analysis — FY2024

## Overview
An end-to-end data analysis project examining North Carolina's FY2024 government expenditure data. The project involved cleaning and transforming over 205,000 raw budget line items using Python, then building an interactive Tableau dashboard to surface spending trends, budget variances, and anomalies across 32 state agencies — the same type of analysis performed by public sector audit teams.

**Live Dashboard:** [View on Tableau Public](https://public.tableau.com/views/NCStateBudget-FY2024_17816826573970/NCStateBudgetDashboard)

---

## Tools & Technologies
| Tool | Purpose |
|------|---------|
| Python (Pandas) | Data cleaning, transformation, outlier detection |
| Tableau Public | Interactive dashboard and visualization |
| NC OpenBudget | Data source (public government expenditure data) |

---

## Dataset
- **Source:** NC OpenBudget (nc.gov/government/open-budget)
- **Size:** 205,602 rows × 12 columns
- **Coverage:** FY2024 (July 1, 2023 – June 30, 2024)
- **Key fields:** Agency, Committee, Fund Code, Budget Type (Actual / Original Budget / Adjusted Budget), Requirement ($), Receipts ($), Net Appropriation ($)

---

## What I Did

### 1. Data Cleaning (Python / Pandas)
- Converted currency columns from accounting text format (e.g. `$1,234,567`) to numeric
- Standardized inconsistent category labels (e.g. `Aid And Public Assistance` → `Aid & Public Assistance`) — reduced from 18 to 16 unique account groups
- Trimmed whitespace across all text columns
- Set Fiscal Year as a label field to prevent accidental aggregation
- Reshaped data from long format (one row per budget type) to wide format (Actual, Original Budget, Adjusted Budget side by side) for variance analysis

### 2. Variance Analysis
- Calculated budget variance: `Variance = Actual − Adjusted Budget`
- Calculated variance percentage per agency × account group combination
- Sorted by variance to surface the largest discrepancies

### 3. Interactive Dashboard (Tableau)
Built a 3-chart dashboard with interactive Committee filter:
- **Variance by Agency** — horizontal bar chart sorted by variance, highlighting outliers
- **Actual vs Adjusted Budget by Agency** — side-by-side comparison showing where agencies overspent or underspent
- **Spending by Account Group** — treemap showing where NC spends its money (Aid & Public Assistance, Personal Services, etc.)

---

## Key Findings

### 🔍 Major Anomaly — Department of Transportation
- **Adjusted Budget:** $22.7 billion
- **Actual Spend:** $7.8 billion
- **Variance:** −$14.87 billion (65% underspend)
- Flagged automatically as a statistical outlier by Tableau
- Likely explanation: capital project timing — budgeted funds encumbered but not yet spent in FY2024

### 💰 Total FY2024 Spending
- **Total actual spend:** $73.5 billion
- **Largest spending category:** Aid & Public Assistance ($51.8B — ~70% of total)
- **Second largest:** Personal Services ($10B — salaries)

### 📊 Negative Line Items
- 836 negative actual values identified — confirmed as refunds and accounting corrections, not data errors

---

## Dashboard Features
- **Interactive filters** by Committee (6 state committees)
- **Hover tooltips** showing exact dollar values
- **Sorted views** making the largest anomalies immediately visible
- **Treemap** for spending breakdown by account group

---

## How to Run the Python Script

### Prerequisites
```bash
pip install pandas openpyxl
```

### Steps
1. Download NC FY2024 expenditure CSV from [NC OpenBudget](https://www.nc.gov/government/open-budget) (Bulk Download section)
2. Place CSV in the same folder as the script
3. Run:
```bash
python3 nc_budget_analysis.py
```
4. Outputs: cleaned Excel files ready for Tableau

---

## What I Learned
- How to work with real government accounting data — messy formats, negative values, multi-year structures
- How to identify and contextualize statistical outliers rather than just flagging them
- How to build dashboards that tell a clear story rather than just displaying data
- The difference between budgeted, adjusted, and actual spending in public sector accounting

---

## Project Structure
```
nc-budget-analysis/
├── data/
│   └── N_C_Budget_Data_FY2024.csv         # Raw data from NC OpenBudget
├── outputs/
│   ├── NC_Spending_FY2024_CLEAN.csv       # Full cleaned dataset
│   └── NC_Agency_Variance_FY2024.csv      # Variance summary (Tableau-ready)
├── nc_budget_analysis.py                   # Python cleaning script
└── README.md
```

---

## Author
**Ishwarya Gandamsetty**
- LinkedIn: [linkedin.com/in/ishwarya3](https://linkedin.com/in/ishwarya3)
- GitHub: [github.com/IG-08](https://github.com/IG-08)
- Tableau: [public.tableau.com/app/profile/ishwarya.gandamsetty](https://public.tableau.com/views/NCStateBudget-FY2024_17816826573970/NCStateBudgetDashboard)
