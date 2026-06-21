import pandas as pd
import os

path = r"C:\Users\greebo\.cache\kagglehub\datasets\debashish311601\commodity-prices\versions\18"

df = pd.read_csv(os.path.join(path, "commodity_futures.csv"))
print(df.shape)
df.head()
import pandas as pd
import os

path = r"C:\Users\greebo\.cache\kagglehub\datasets\debashish311601\commodity-prices\versions\18"
df = pd.read_csv(os.path.join(path, "commodity_futures.csv"))

# 1. Shape & dtypes
print("Shape:", df.shape)
print("\nDtypes:\n", df.dtypes)
print("\nMemory:", round(df.memory_usage(deep=True).sum() / 1024**2, 2), "MB")

# 2. Nulls
null_counts = df.isnull().sum()
null_pct = (df.isnull().mean() * 100).round(2)
print("\nNull summary:")
print(pd.DataFrame({"null_count": null_counts, "null_%": null_pct}))

# 3. Duplicates
print("\nDuplicate rows:", df.duplicated().sum())

# 4. Summary stats
print("\nNumeric summary:")
print(df.describe())

# 5. Column names
print("\nColumns:", df.columns.tolist())
import pandas as pd
import os

# ── Load ───────────────────────────────────────────────────────────────
path = r"C:\Users\greebo\.cache\kagglehub\datasets\debashish311601\commodity-prices\versions\18"
df = pd.read_csv(os.path.join(path, "commodity_futures.csv"))

# ── Clean ──────────────────────────────────────────────────────────────
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Drop GASOLINE, forward-fill the rest
df = df.drop(columns=["GASOLINE"])

commodity_cols = [c for c in df.columns if c != "Date"]
df[commodity_cols] = df[commodity_cols].ffill()

# ── Reshape to long format ─────────────────────────────────────────────
df_long = df.melt(
    id_vars="Date",
    value_vars=commodity_cols,
    var_name="Commodity",
    value_name="Price"
)

# ── Add helper columns useful in Power BI ─────────────────────────────
df_long["Year"]    = df_long["Date"].dt.year
df_long["Month"]   = df_long["Date"].dt.month
df_long["MonthName"] = df_long["Date"].dt.strftime("%b")   # Jan, Feb...
df_long["Quarter"] = df_long["Date"].dt.quarter

# Commodity category — useful for slicers/grouping
category_map = {
    "NATURAL GAS": "Energy",    "WTI CRUDE": "Energy",
    "BRENT CRUDE": "Energy",    "LOW SULPHUR GAS OIL": "Energy",
    "ULS DIESEL": "Energy",
    "GOLD": "Metals",           "SILVER": "Metals",
    "COPPER": "Metals",         "ALUMINIUM": "Metals",
    "ZINC": "Metals",           "NICKEL": "Metals",
    "SOYBEANS": "Agriculture",  "CORN": "Agriculture",
    "WHEAT": "Agriculture",     "HRW WHEAT": "Agriculture",
    "SOYBEAN OIL": "Agriculture", "SOYBEAN MEAL": "Agriculture",
    "SUGAR": "Agriculture",     "COFFEE": "Agriculture",
    "COTTON": "Agriculture",
    "LIVE CATTLE": "Livestock", "LEAN HOGS": "Livestock",
}
df_long["Category"] = df_long["Commodity"].map(category_map)

# ── Save ───────────────────────────────────────────────────────────────
out_path = r"C:\GIT\comm\commodities\commodity_powerbi.csv"
df_long.to_csv(out_path, index=False)

print(f"Done. {len(df_long):,} rows saved to:")
print(out_path)
print("\nSample:")
print(df_long.head(10))
import pandas as pd
import os

path = r"C:\Users\greebo\.cache\kagglehub\datasets\debashish311601\commodity-prices\versions\18"
df = pd.read_csv(os.path.join(path, "commodity_futures.csv"))

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)
df = df.drop(columns=["GASOLINE"])

commodity_cols = [c for c in df.columns if c != "Date"]
df[commodity_cols] = df[commodity_cols].ffill()

# Get first and last valid price for each commodity
first_prices = df[commodity_cols].iloc[1]
last_prices = df[commodity_cols].iloc[-1]

# Calculate % increase
pct_change = ((last_prices - first_prices) / first_prices * 100).round(2)

# Build summary table
summary = pd.DataFrame({
    "Commodity": pct_change.index,
    "First Price": first_prices.values,
    "Last Price": last_prices.values,
    "Pct Change": pct_change.values
}).sort_values("Pct Change", ascending=False).reset_index(drop=True)

print(summary)

# Save for Power BI
out = r"C:\GIT\comm\commodities\commodity_pct_change.csv"
summary.to_csv(out, index=False)
print(f"\nSaved to {out}")

import pandas as pd
import os

path = r"C:\Users\greebo\.cache\kagglehub\datasets\debashish311601\commodity-prices\versions\18"
df = pd.read_csv(os.path.join(path, "commodity_futures.csv"))

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)
df = df.drop(columns=["GASOLINE"])

commodity_cols = [c for c in df.columns if c != "Date"]
df[commodity_cols] = df[commodity_cols].ffill()

# Get first price per commodity (anchor)
first_prices = df[commodity_cols].iloc[1]

# Calculate % change from first price for every row
pct_df = df[commodity_cols].div(first_prices) * 100

# Add date back
pct_df.insert(0, "Date", df["Date"])

# Melt to long format for Power BI
pct_long = pct_df.melt(
    id_vars="Date",
    var_name="Commodity",
    value_name="Indexed Price"
)

pct_long["Indexed Price"] = pct_long["Indexed Price"].round(2)

print(pct_long.head(10))
print(f"\nShape: {pct_long.shape}")

# Save
out = r"C:\GIT\comm\commodities\commodity_indexed.csv"
pct_long.to_csv(out, index=False)
print(f"Saved to {out}")