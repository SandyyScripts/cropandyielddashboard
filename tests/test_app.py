import pytest
import pandas as pd
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.data_loader import map_state_to_geojson, filter_data
from utils.analytics import get_top_producing_districts, calculate_correlation_matrix

@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "State": ["Maharashtra", "Maharashtra", "Gujarat"],
        "District": ["PUNE", "MUMBAI", "SURAT"],
        "Crop": ["Rice", "Wheat", "Rice"],
        "Season": ["Kharif", "Rabi", "Kharif"],
        "Year_Numeric": [2018.0, 2018.0, 2019.0],
        "Area": [1000.0, 500.0, 1500.0],
        "Production": [2500.0, 1000.0, 4000.0],
        "Yield": [2.5, 2.0, 2.67],
    })

def test_state_mapping():
    assert map_state_to_geojson("Odisha") == "Orissa"
    assert map_state_to_geojson("Maharashtra") == "Maharashtra"

def test_filter_data(sample_df):
    filtered = filter_data(sample_df, states=["Maharashtra"])
    assert len(filtered) == 2
    assert all(filtered["State"] == "Maharashtra")

def test_top_districts(sample_df):
    top = get_top_producing_districts(sample_df, n=2)
    assert len(top) == 2
    assert top.iloc[0]["Production"] >= top.iloc[1]["Production"]

def test_correlation_matrix(sample_df):
    corr = calculate_correlation_matrix(sample_df)
    assert corr.shape == (3, 3)
    assert corr.loc["Area", "Area"] == 1.0

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
