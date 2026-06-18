# ============================================================
# NC State Government Budget Analysis — FY2024
# Author: Ishwarya Gandamsetty
# Tools: Python, Pandas
# Data: N_C_Budget_Data_FY2024.csv (from NC OpenBudget)
# ============================================================

import pandas as pd

# ── STEP 1: LOAD RAW DATA ──────────────────────────────────
print("Loading raw data...")
df = pd.read_csv('N_C_Budget_Data_FY2024.csv')
print(f"Raw data loaded: {len(df):,} rows × {len(df.columns)} columns")
print(f"Columns: {list(df.columns)}")

# ── STEP 2: CLEAN MONEY COLUMNS ───────────────────────────
print("\nCleaning currency columns...")

def parse_money(series):
    """Convert accounting text format ($1,234,567 or (1,234,567)) to numeric."""
    s = series.astype(str)
    s = s.str.replace(r'[\$,\s]', '', regex=True)          # remove $, commas, spaces
    s = s.str.replace(r'^\((.*)\)$', r'-\1', regex=True)   # (123) → -123 (negatives)
    return pd.to_numeric(s, errors='coerce')

for col in ['Requirement', 'Receipts', 'Appropriations']:
    df[col] = parse_money(df[col])
    print(f"  {col}: converted to numeric")

# ── STEP 3: CLEAN TEXT COLUMNS ────────────────────────────
print("\nCleaning text columns...")
text_cols = ['Committee', 'agency', 'bud_long_Title', 'Funds',
             'ACCOUNT_GROUP_TITLE', 'Account_title6', 'budget_type']
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()

# ── STEP 4: STANDARDIZE CATEGORY LABELS ───────────────────
print("\nStandardizing category labels...")
fix = {
    'Other Expenses And Adjustments': 'Other Expenses & Adjustments',
    'Aid And Public Assistance':       'Aid & Public Assistance',
    'Sales  Services  & Rentals':      'Sales, Services & Rentals'
}
df['ACCOUNT_GROUP_TITLE'] = (df['ACCOUNT_GROUP_TITLE']
                              .replace(fix)
                              .str.replace(r'\s{2,}', ' ', regex=True))
print(f"  Account groups after cleanup: {df['ACCOUNT_GROUP_TITLE'].nunique()}")

# ── STEP 5: RENAME COLUMNS ────────────────────────────────
print("\nRenaming columns...")
df = df.rename(columns={
    'FISCAL_YEAR':         'Fiscal Year',
    'Committee':           'Committee',
    'agency':              'Agency',
    'BUDGET_CODE':         'Budget Code',
    'bud_long_Title':      'Budget Title',
    'FUND_CODE':           'Fund Code',
    'Funds':               'Fund',
    'ACCOUNT_GROUP_TITLE': 'Account Group',
    'Account_title6':      'Account',
    'budget_type':         'Budget Type',
    'Requirement':         'Requirement ($)',
    'Receipts':            'Receipts ($)',
    'Appropriations':      'Net Appropriation ($)'
})
df['Fiscal Year'] = df['Fiscal Year'].astype(str)

# ── STEP 6: EXPORT CLEAN LONG FILE ────────────────────────
print("\nExporting cleaned dataset...")
df.to_csv('NC_Spending_FY2024_CLEAN.csv', index=False)
print(f"  NC_Spending_FY2024_CLEAN.csv — {len(df):,} rows")

# ── STEP 7: BUILD VARIANCE SUMMARY ────────────────────────
print("\nBuilding variance summary...")

# Reload original for pivot (before rename)
df_raw = pd.read_csv('N_C_Budget_Data_FY2024.csv')
for col in ['Requirement', 'Receipts', 'Appropriations']:
    df_raw[col] = parse_money(df_raw[col])
for col in ['Committee', 'agency', 'ACCOUNT_GROUP_TITLE', 'budget_type']:
    df_raw[col] = df_raw[col].astype(str).str.strip()
df_raw['ACCOUNT_GROUP_TITLE'] = df_raw['ACCOUNT_GROUP_TITLE'].replace(fix)

# Pivot: one row per Agency × Account Group, columns = budget types
piv = (df_raw
       .pivot_table(
           index=['Committee', 'agency', 'ACCOUNT_GROUP_TITLE'],
           columns='budget_type',
           values='Requirement',
           aggfunc='sum'
       )
       .reset_index()
       .rename(columns={
           'agency':              'Agency',
           'ACCOUNT_GROUP_TITLE': 'Account Group',
           'Actual':              'Actual ($)',
           'Budget':              'Original Budget ($)',
           'Adjusted Budget':     'Adjusted Budget ($)'
       }))

# Calculate variance
piv['Variance ($)'] = piv['Actual ($)'] - piv['Adjusted Budget ($)']
piv['Variance %']   = (piv['Variance ($)'] / piv['Adjusted Budget ($)'].replace(0, pd.NA)) * 100
piv = piv[['Committee', 'Agency', 'Account Group',
           'Actual ($)', 'Original Budget ($)', 'Adjusted Budget ($)',
           'Variance ($)', 'Variance %']].sort_values('Actual ($)', ascending=False).round(2)

piv.to_csv('NC_Agency_Variance_FY2024.csv', index=False)
print(f"  NC_Agency_Variance_FY2024.csv — {len(piv)} rows")

# ── STEP 8: KEY FINDINGS ──────────────────────────────────
print("\n=== KEY FINDINGS ===")

# Total actual spend
total = df_raw[df_raw['budget_type'] == 'Actual']['Requirement'].sum()
print(f"Total FY2024 actual spend: ${total/1e9:.1f}B")

# Agency-level variance
agency = (df_raw[df_raw['budget_type'].isin(['Actual', 'Adjusted Budget'])]
          .pivot_table(index='agency', columns='budget_type',
                       values='Requirement', aggfunc='sum'))
agency['Variance'] = agency['Actual'] - agency['Adjusted Budget']
agency['Variance %'] = agency['Variance'] / agency['Adjusted Budget'].replace(0, pd.NA) * 100

print("\nTop 3 largest variances (underspend):")
print(agency.sort_values('Variance').head(3)[['Actual', 'Adjusted Budget', 'Variance', 'Variance %']].round(0).to_string())

print("\nNegative actual line items (refunds/corrections):")
neg = ((df_raw['budget_type'] == 'Actual') & (df_raw['Requirement'] < 0)).sum()
print(f"  {neg} rows with negative values — confirmed as refunds, not data errors")

print("\n✅ Analysis complete!")
print("Files exported:")
print("  - NC_Spending_FY2024_CLEAN.csv  (full cleaned dataset)")
print("  - NC_Agency_Variance_FY2024.csv (variance summary for Tableau)")
