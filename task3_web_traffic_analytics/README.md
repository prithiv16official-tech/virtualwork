# Web Traffic Analytics — Task 3

## Objective
Examine website traffic data to understand user behavior, identify page views, session activity, engagement, drop-off points, and user journeys.

## Project Structure
- `data/website_traffic.csv` — synthetic GA4-style session data
- `analysis/traffic_analysis.ipynb` — analysis notebook
- `analysis/traffic_analysis.py` — Python analysis script
- `charts/` — analysis charts
- `dashboard/dashboard.png` — combined dashboard
- `report/web_traffic_analysis.pdf` — final report
- `report/quick_findings.txt` — short findings

## User Journey
Home → Products → Product Details → Cart → Checkout → Confirmation

## Metrics
Users, sessions, page views, average engagement time, traffic sources, exit pages, funnel drop-off and conversion rate.

## Run
```bash
pip install pandas matplotlib jupyter
jupyter notebook analysis/traffic_analysis.ipynb
```

## Important
The supplied CSV is synthetic demonstration data. It is not a real GA4 export. Replace it with authorized real analytics data before presenting the numbers as actual website results.
