# Task 5 — Interactive Dashboard Development

## Objective
Create an interactive dashboard that presents key insights clearly and effectively. The dashboard communicates trends, performance metrics and actionable insights for decision-making.

## Project structure
```text
task5_interactive_dashboard_development/
├── data/
│   └── dashboard_sales_data.csv
├── dashboard/
│   ├── app.py
│   ├── requirements.txt
│   └── dashboard_preview.png
├── analysis/
│   ├── dashboard_analysis.py
│   └── interactive_dashboard_analysis.ipynb
├── charts/
│   ├── monthly_revenue_trend.png
│   ├── revenue_by_region.png
│   ├── revenue_by_product.png
│   └── orders_by_channel.png
├── report/
│   ├── interactive_dashboard_report.md
│   └── quick_findings.txt
└── README.md
```

## Run the dashboard

### 1. Open the project folder
```bash
cd task5_interactive_dashboard_development
```

### 2. Install packages
```bash
pip install -r dashboard/requirements.txt
```

### 3. Start Streamlit
```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## Dashboard interactions
Use the sidebar to filter:
- Region
- Product
- Channel
- Month range

The KPI cards and charts update according to the selected filters.

## KPIs
- Revenue
- Orders
- Customers
- Conversion rate

## Visualizations
- Monthly revenue trend
- Revenue by region
- Revenue by product
- Channel performance
- Filtered data table

## Dataset note
The included dataset is synthetic and was created for learning, portfolio and demonstration purposes.

## Suggested GitHub description
> Interactive Streamlit dashboard for monitoring sales KPIs, trends, regional performance, product performance and channel results using filters and dynamic visualizations.

## Suggested GitHub topics
`python` `streamlit` `dashboard` `data-visualization` `pandas` `plotly` `analytics` `kpi`

## Reference
Dashboard design principles were informed by Microsoft Power BI and Tableau guidance on KPI selection, visual hierarchy, appropriate chart choice and interactive filters.
