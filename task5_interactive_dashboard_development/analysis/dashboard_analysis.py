import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "dashboard_sales_data.csv")

monthly = df.groupby("month", as_index=False).agg(
    revenue=("revenue","sum"),
    orders=("orders","sum"),
    customers=("customers","sum"),
    sessions=("sessions","sum")
)
monthly["conversion_rate"] = monthly["customers"] / monthly["sessions"] * 100

region = df.groupby("region", as_index=False).agg(
    revenue=("revenue","sum"), orders=("orders","sum")
).sort_values("revenue", ascending=False)

product = df.groupby("product", as_index=False).agg(
    revenue=("revenue","sum"), orders=("orders","sum")
).sort_values("revenue", ascending=False)

print("Total revenue:", round(df["revenue"].sum(), 2))
print("Total orders:", int(df["orders"].sum()))
print("Total customers:", int(df["customers"].sum()))
print("Overall conversion rate:", round(df["customers"].sum()/df["sessions"].sum()*100, 2), "%")
print("\nMonthly summary:\n", monthly)
print("\nRegional ranking:\n", region)
print("\nProduct ranking:\n", product)
