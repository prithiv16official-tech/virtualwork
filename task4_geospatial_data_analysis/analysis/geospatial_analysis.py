# Geospatial Data Analysis — Task 4
import pandas as pd
import matplotlib.pyplot as plt
import folium
from folium.plugins import HeatMap

df = pd.read_csv("../data/sales_geospatial_data.csv")

# Basic metrics
print(df[["sales","orders","demand_index","presence_index","market_gap","opportunity_score"]].describe())

# High-demand / low-presence opportunities
opportunities = df.sort_values("opportunity_score", ascending=False)
print(opportunities[["city","demand_index","presence_index","market_gap","opportunity_score"]].head(10))

# Sales by city
sales = df.sort_values("sales", ascending=False)
plt.figure(figsize=(10,6))
plt.bar(sales["city"], sales["sales"])
plt.title("Sales by City")
plt.ylabel("Sales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("../charts/sales_by_city.png", dpi=160)
plt.show()

# Market gap
gap = df.sort_values("market_gap", ascending=False)
plt.figure(figsize=(10,6))
plt.bar(gap["city"], gap["market_gap"])
plt.title("Market Gap: Demand vs Presence")
plt.ylabel("Gap score")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("../charts/market_gap.png", dpi=160)
plt.show()

# Interactive map
m = folium.Map(location=[20.5, 78.9], zoom_start=5, tiles="OpenStreetMap")
HeatMap(df[["latitude","longitude","demand_index"]].values.tolist()).add_to(m)
for _,r in df.iterrows():
    folium.CircleMarker(
        [r.latitude,r.longitude], radius=7,
        popup=f"{r.city}<br>Sales: ₹{r.sales:,.0f}<br>Demand: {r.demand_index}<br>Presence: {r.presence_index}<br>Gap: {r.market_gap}<br>Opportunity: {r.opportunity_score}",
        tooltip=r.city
    ).add_to(m)
m.save("../maps/geospatial_sales_map.html")
