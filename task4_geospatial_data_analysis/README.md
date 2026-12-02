# Geospatial Data Analysis — Task 4

## Objective
Analyze location-based sales data to identify optimal areas for business expansion, visualize sales geographically, and detect regions with high demand but low market presence.

## Tools
- Python
- Pandas
- Matplotlib
- Folium
- GeoPandas-compatible workflow

GeoPandas supports interactive mapping through Folium/Leaflet, while Folium can add markers and heatmaps to geographic data. 

## Dataset
`data/sales_geospatial_data.csv` is a synthetic demonstration dataset containing:
- latitude / longitude
- population
- our store count
- competitor store count
- orders
- average order value
- sales
- demand index
- presence index
- market gap
- opportunity score

## Method
Market gap = Demand Index − Presence Index, with negative values clipped to zero.

Opportunity Score combines:
- 60% demand
- 40% lack of presence

Higher opportunity scores indicate areas worth investigating for expansion.

## Outputs
- `analysis/geospatial_analysis.ipynb`
- `analysis/geospatial_analysis.py`
- `maps/geospatial_sales_map.html`
- `charts/sales_by_city.png`
- `charts/market_gap.png`
- `report/top_expansion_opportunities.csv`
- `report/geospatial_analysis.pdf`

## Run
```bash
pip install pandas matplotlib folium geopandas jupyter
jupyter notebook analysis/geospatial_analysis.ipynb
```

## Important
The dataset is synthetic. The expansion recommendations are demonstration findings, not real market recommendations. For real decisions, combine actual sales, competitor locations, demographics, accessibility, rent, and customer travel patterns.
