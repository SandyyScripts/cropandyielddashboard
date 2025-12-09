# Crop Dashboard

A Streamlit dashboard for analyzing crop production and yield trends across Indian states and districts.

## Features

- **Dashboard View**: Filter by state, district, crop, season, and year. See correlation matrices, top producers, yield trends, and time series charts.
- **Map View**: Interactive choropleth map showing yield by state. Select a state to zoom in and see district-level breakdown.

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Data

- `crop_data.csv` – Production data with columns: State, District, Crop, Season, Year, Area, Production, Yield
- `india_state_geo.json` – GeoJSON for India state boundaries


## Run Tests

```bash
pytest tests/
```
