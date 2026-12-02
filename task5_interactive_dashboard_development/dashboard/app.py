import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Performance Dashboard", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("data/dashboard_sales_data.csv")

df = load_data()
df["month"] = pd.to_datetime(df["month"])

st.title("📊 Sales Performance Dashboard")
st.caption("Interactive executive dashboard for revenue, orders, customers and conversion performance.")

with st.sidebar:
    st.header("Filters")
    regions = st.multiselect("Region", sorted(df["region"].unique()), default=list(sorted(df["region"].unique())))
    products = st.multiselect("Product", sorted(df["product"].unique()), default=list(sorted(df["product"].unique())))
    channels = st.multiselect("Channel", sorted(df["channel"].unique()), default=list(sorted(df["channel"].unique())))
    date_range = st.date_input(
        "Month range",
        [df["month"].min().date(), df["month"].max().date()]
    )

    filtered = df[
        df["region"].isin(regions) &
        df["product"].isin(products) &
        df["channel"].isin(channels) &
        (df["month"].dt.date >= date_range[0]) &
        (df["month"].dt.date <= date_range[-1])
    ]

if filtered.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

revenue = filtered["revenue"].sum()
orders = filtered["orders"].sum()
customers = filtered["customers"].sum()
conversion = customers / filtered["sessions"].sum() * 100

c1, c2, c3, c4 = st.columns(4)
c1.metric("Revenue", f"₹{revenue/1e7:.2f} Cr")
c2.metric("Orders", f"{orders:,}")
c3.metric("Customers", f"{customers:,}")
c4.metric("Conversion Rate", f"{conversion:.2f}%")

st.divider()

monthly = filtered.groupby("month", as_index=False).agg(revenue=("revenue","sum"), orders=("orders","sum"))
fig = px.line(monthly, x="month", y="revenue", markers=True, title="Revenue Trend")
fig.update_yaxes(tickprefix="₹", tickformat=",.0f")
st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)

with left:
    region = filtered.groupby("region", as_index=False).agg(revenue=("revenue","sum")).sort_values("revenue", ascending=False)
    fig_r = px.bar(region, x="region", y="revenue", title="Revenue by Region", text_auto=".2s")
    fig_r.update_yaxes(tickprefix="₹")
    st.plotly_chart(fig_r, use_container_width=True)

with right:
    product = filtered.groupby("product", as_index=False).agg(revenue=("revenue","sum")).sort_values("revenue", ascending=False)
    fig_p = px.bar(product, x="product", y="revenue", title="Revenue by Product", text_auto=".2s")
    fig_p.update_yaxes(tickprefix="₹")
    st.plotly_chart(fig_p, use_container_width=True)

st.subheader("Channel Performance")
channel = filtered.groupby("channel", as_index=False).agg(orders=("orders","sum"), revenue=("revenue","sum"))
fig_c = px.bar(channel, x="channel", y=["orders","revenue"], barmode="group", title="Orders and Revenue by Channel")
st.plotly_chart(fig_c, use_container_width=True)

st.subheader("Filtered Data")
st.dataframe(filtered.sort_values("month", ascending=False), use_container_width=True)

st.info("Decision insight: use the filters to compare regions, products and channels. Focus follow-up on the strongest revenue segments and investigate months or regions where performance falls.")
