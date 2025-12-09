# 🌾 Crop Production & Yield Dashboard

A decision-support dashboard built with Streamlit for analyzing crop production, yield trends, and identifying regions with declining agricultural performance across Indian states and districts.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Table of Contents

- [Features](#-features)
- [Screenshots](#-screenshots)
- [Quick Start](#-quick-start)
- [Project Structure](#-project-structure)
- [Data Schema](#-data-schema)
- [Usage Guide](#-usage-guide)
- [Testing](#-testing)
- [Performance](#-performance)
- [API Reference](#-api-reference)
- [Contributing](#-contributing)

## ✨ Features

### 📊 Dashboard View
| Feature | Description |
|---------|-------------|
| **Multi-filter System** | Filter by State, District, Crop, Season, and Year Range |
| **Correlation Matrix** | Visualize relationships between Area, Production, and Yield |
| **Top Producing Districts** | Bar chart showing highest producing districts |
| **Yield vs Area Analysis** | Scatter plot of top districts by production |
| **Time Series Trends** | Track Area, Production, and Yield over years |
| **State-wise Yield** | Compare average yields across states |
| **Crop Production Trends** | Track production trends for top 5 crops |
| **Yield Decline Alerts** | ⚠️ Automatic detection of >10% yield decline over 5 years |
| **Policy Brief Export** | 📥 Download comprehensive policy recommendations |

### 🗺️ Map View
| Feature | Description |
|---------|-------------|
| **Choropleth Map** | State-level yield visualization using GeoJSON |
| **State Details Panel** | View Area, Production, Yield metrics for selected state |
| **District Analysis** | Yield trends and production charts for top districts |
| **Interactive Selection** | Click states or use dropdown to explore data |

## 📸 Screenshots

### Dashboard
```
┌─────────────────────────────────────────────────────────────┐
│  🌾 Crop Production & Yield Dashboard                       │
├─────────────────────────────────────────────────────────────┤
│  Filters: [State ▼] [District ▼] [Crop ▼] [Season ▼] [Year]│
├──────────────────────────┬──────────────────────────────────┤
│  Correlation Matrix      │  Time Series Trends              │
│  [Heatmap]              │  [Area/Production/Yield Lines]   │
├──────────────────────────┼──────────────────────────────────┤
│  Top Producing Districts│  Yield by State                  │
│  [Horizontal Bar]       │  [Horizontal Bar]                │
├──────────────────────────┼──────────────────────────────────┤
│  Yield vs Area          │  Crop Production Trends          │
│  [Scatter Plot]         │  [Multi-line Chart]              │
└──────────────────────────┴──────────────────────────────────┘
```

### Map View
```
┌─────────────────────────────────────────────────────────────┐
│  🗺️ Map View                                                │
├─────────────────────────────────────────────────────────────┤
│  [State ▼]        [Crop ▼]         [Year Slider]           │
├───────────────────────────────┬─────────────────────────────┤
│                               │  📍 Maharashtra Details     │
│     India Choropleth Map      │  ├─ Area: 1,234,567 Ha     │
│     [YlGn Color Scale]        │  ├─ Production: 5,678 T    │
│                               │  └─ Avg Yield: 2.45 T/Ha   │
├───────────────────────────────┴─────────────────────────────┤
│  District Yield Trends      │  District Production         │
│  [Line Chart]               │  [Bar Chart]                 │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/crop-dashboard.git
cd crop-dashboard

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
streamlit run app.py
```

### Access the Dashboard
Open your browser and navigate to `http://localhost:8501`

## 📁 Project Structure

```
crop-dashboard/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── crop_data.csv              # Crop production dataset (~31MB)
├── india_state_geo.json       # India GeoJSON (~23MB)
│
├── utils/                      # Utility modules
│   ├── __init__.py            # Package exports
│   ├── data_loader.py         # Data loading and preprocessing
│   ├── analytics.py           # Analytical functions
│   ├── charts.py              # Plotly chart functions
│   └── export.py              # Policy brief generation
│
└── tests/                      # Test suite
    ├── __init__.py
    └── test_app.py            # Unit and integration tests
```

## 📊 Data Schema

### crop_data.csv

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| `State` | String | Indian state name | "Maharashtra" |
| `District` | String | District within state | "PUNE" |
| `Crop` | String | Crop name | "Rice", "Wheat" |
| `Season` | String | Agricultural season | "Kharif", "Rabi" |
| `Year` | String | Crop year | "2018-19" |
| `Area` | Float | Land area in Hectares | 1234.56 |
| `Production` | Float | Production in Tonnes | 5678.90 |
| `Yield` | Float | Yield (Tonnes/Hectare) | 2.45 |

### india_state_geo.json

GeoJSON FeatureCollection with properties:
- `NAME_1`: State name (used for choropleth mapping)
- `geometry`: State boundary polygons

### State Name Mapping

Due to historical naming differences, the following mappings are applied:

| CSV Name | GeoJSON Name |
|----------|--------------|
| Andaman and Nicobar Islands | Andaman and Nicobar |
| Odisha | Orissa |
| Uttarakhand | Uttaranchal |
| Telangana | Andhra Pradesh |
| Laddakh | Jammu and Kashmir |

## 📖 Usage Guide

### 1. Dashboard Filtering

```
Step 1: Select states from the STATE dropdown
Step 2: (Optional) Select specific districts
Step 3: Choose crops and seasons to analyze
Step 4: Adjust the year range slider
```

### 2. Understanding Yield Decline Alerts

The dashboard automatically detects regions with:
- **>10% yield decline** over a **5-year period**
- Compares average yield of the first 5 years vs last 5 years

### 3. Exporting Policy Brief

Click the **📥 Download Brief** button to export:
- Executive summary
- Filter criteria used
- Key statistics
- Yield decline alerts table
- Risk assessment
- Recommendations

## 🧪 Testing

### Run All Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests with verbose output
pytest tests/test_app.py -v

# Run with coverage report
pytest tests/ --cov=utils --cov-report=html

# View coverage report
open htmlcov/index.html
```

### Test Categories

| Category | Tests | Description |
|----------|-------|-------------|
| Data Loader | 8 | State mapping, filtering, year ranges |
| Analytics | 7 | Yield decline, correlations, aggregations |
| Export | 3 | Policy brief generation |
| Integration | 2 | End-to-end workflows |
| Performance | 1 | Large dataset handling |

## ⚡ Performance

### Optimizations Implemented

1. **Data Caching**: `@st.cache_data` for CSV and GeoJSON loading
2. **Session State**: Prevents redundant data reloads
3. **Map Optimization**: `returned_objects=[]` prevents re-renders
4. **Lazy Loading**: Charts render only when data available

### Benchmarks

| Operation | Time |
|-----------|------|
| Initial data load | ~2-3 seconds |
| Filter application | <100ms |
| Chart render | <200ms |
| Map render | ~500ms |

## 📚 API Reference

### utils.data_loader

```python
load_crop_data(filepath: str) -> pd.DataFrame
    """Load and preprocess crop CSV data."""

load_geojson(filepath: str) -> dict
    """Load GeoJSON for India states."""

filter_data(df, states, districts, crops, seasons, year_range) -> pd.DataFrame
    """Apply multiple filters to data."""
```

### utils.analytics

```python
calculate_yield_decline(df, years=5, threshold=0.10) -> pd.DataFrame
    """Find regions with yield decline > threshold over years."""

get_top_producing_districts(df, n=10) -> pd.DataFrame
    """Get top N districts by total production."""

calculate_correlation_matrix(df) -> pd.DataFrame
    """Calculate Area/Production/Yield correlation."""
```

### utils.charts

```python
create_correlation_heatmap(corr_df) -> go.Figure
create_bar_chart(df, x, y, orientation='h') -> go.Figure
create_scatter_plot(df, top_n=20) -> go.Figure
create_time_series(yearly_df) -> go.Figure
create_line_chart(df, x, y, color) -> go.Figure
```

### utils.export

```python
generate_policy_brief(df, declining, filters) -> str
    """Generate markdown policy brief."""

download_brief_as_markdown(content) -> bytes
    """Convert to downloadable bytes."""
```

## 🎯 Key Insights Generated

1. **Yield Decline Detection**: Automatically surfaces states/districts with >10% yield decline
2. **Regional Hotspots**: Identifies top producing districts and states
3. **Temporal Trends**: Shows production and yield changes over time
4. **Crop Comparison**: Compares performance across different crops
5. **Policy Recommendations**: Auto-generated actionable recommendations

## 👥 Target Users

- State Agriculture Officers
- Policy Analysts
- Agricultural Researchers
- Government Decision Makers
- Agricultural Extension Workers

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is for assessment purposes.

## 📞 Support

For questions or issues:
- Create a GitHub issue
- Contact the Agricultural Analytics Team

---

**Built with ❤️ using Streamlit, Plotly, and Folium**
