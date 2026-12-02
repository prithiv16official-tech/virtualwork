# Web Traffic Analytics — Task 3

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/website_traffic.csv")

print("Users:", df["session_id"].nunique())
print("Sessions:", len(df))
print("Page views:", df["page_views"].sum())
print("Average engagement (minutes):", round(df["engagement_seconds"].mean()/60, 2))
print("Conversion rate (%):", round(df["converted"].mean()*100, 2))

pages = ["Home","Products","Product Details","Cart","Checkout","Confirmation"]
page_views = pd.DataFrame({
    "page": pages,
    "views": [df["journey"].str.contains(p, regex=False).sum() for p in pages]
}).sort_values("views", ascending=False)
print("\nPage views\n", page_views)

traffic = df.groupby("source").agg(
    sessions=("session_id","count"),
    avg_engagement_seconds=("engagement_seconds","mean")
).sort_values("sessions", ascending=False)
print("\nTraffic sources\n", traffic)

funnel = pd.DataFrame({
    "stage": pages,
    "sessions": [df["journey"].str.contains(p, regex=False).sum() for p in pages]
})
funnel["dropoff_rate"] = 1 - funnel["sessions"].shift(-1) / funnel["sessions"]
funnel.loc[funnel.index[-1], "dropoff_rate"] = None
print("\nFunnel\n", funnel)

# Example chart
plt.figure(figsize=(9,5))
plt.bar(page_views["page"], page_views["views"])
plt.title("Page Views by Page")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("../charts/page_views.png", dpi=160)
plt.show()
