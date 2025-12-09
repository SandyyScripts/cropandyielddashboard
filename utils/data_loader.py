import pandas as pd
import streamlit as st
import json
from typing import Dict, List, Optional, Tuple

STATE_NAME_MAP = {
    "Andaman and Nicobar Islands": "Andaman and Nicobar",
    "Odisha": "Orissa",
    "Uttarakhand": "Uttaranchal",
    "Telangana": "Andhra Pradesh",
    "Laddakh": "Jammu and Kashmir",
}

def map_state_to_geojson(state_name: str) -> str:
    return STATE_NAME_MAP.get(state_name, state_name)

@st.cache_data(show_spinner=False)
def load_crop_data(filepath: str = "crop_data.csv") -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df.columns = df.columns.str.strip()
    df["Year_Numeric"] = df["Year"].str.extract(r"(\d{4})").astype(float)
    df["Area"] = pd.to_numeric(df["Area"], errors="coerce")
    df["Production"] = pd.to_numeric(df["Production"], errors="coerce")
    df["Yield"] = pd.to_numeric(df["Yield"], errors="coerce")
    df["State"] = df["State"].str.strip()
    df["District"] = df["District"].str.strip().str.upper()
    df["Crop"] = df["Crop"].str.strip()
    df["Season"] = df["Season"].str.strip()
    df["State_GeoJSON"] = df["State"].apply(map_state_to_geojson)
    return df

@st.cache_data(show_spinner=False)
def load_geojson(filepath: str = "india_state_geo.json") -> dict:
    with open(filepath, "r") as f:
        return json.load(f)

def get_filter_options(df: pd.DataFrame) -> Dict[str, List]:
    return {
        "states": sorted(df["State"].dropna().unique().tolist()),
        "seasons": sorted(df["Season"].dropna().unique().tolist()),
        "crops": sorted(df["Crop"].dropna().unique().tolist()),
    }

def get_districts_for_states(df: pd.DataFrame, states: List[str]) -> List[str]:
    if not states:
        return []
    return sorted(df[df["State"].isin(states)]["District"].dropna().unique().tolist())

def filter_data(df: pd.DataFrame, states: Optional[List[str]] = None, districts: Optional[List[str]] = None,
                crops: Optional[List[str]] = None, seasons: Optional[List[str]] = None,
                years: Optional[List[int]] = None) -> pd.DataFrame:
    filtered = df.copy()
    if states: filtered = filtered[filtered["State"].isin(states)]
    if districts: filtered = filtered[filtered["District"].isin(districts)]
    if crops: filtered = filtered[filtered["Crop"].isin(crops)]
    if seasons: filtered = filtered[filtered["Season"].isin(seasons)]
    if years: filtered = filtered[filtered["Year_Numeric"].isin(years)]
    return filtered

def get_year_range_for_state(df: pd.DataFrame, state: str) -> Tuple[int, int]:
    state_df = df[df["State"] == state]
    if state_df.empty:
        return (1997, 2020)
    return (int(state_df["Year_Numeric"].min()), int(state_df["Year_Numeric"].max()))
