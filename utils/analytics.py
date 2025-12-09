import pandas as pd
from typing import Tuple

def get_top_producing_districts(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()
    top = df.groupby(["State", "District"])["Production"].sum().reset_index().nlargest(n, "Production")
    top["Label"] = top["District"] + " (" + top["State"].str[:3] + ")"
    return top

def calculate_correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    return df[["Area", "Production", "Yield"]].corr()

def get_state_yield_summary(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()
    return df.groupby("State")["Yield"].mean().reset_index().nlargest(top_n, "Yield")

def get_yearly_aggregates(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()
    return df.groupby("Year").agg({"Area": "sum", "Production": "sum", "Yield": "mean"}).reset_index()

def get_crop_production_trends(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()
    top_crops = df.groupby("Crop")["Production"].sum().nlargest(top_n).index.tolist()
    return df[df["Crop"].isin(top_crops)].groupby(["Year", "Crop"])["Production"].sum().reset_index()

def get_district_trends(df: pd.DataFrame, state: str, top_n: int = 5) -> Tuple[pd.DataFrame, pd.DataFrame]:
    state_data = df[df["State"] == state]
    if state_data.empty:
        return pd.DataFrame(), pd.DataFrame()
    top_districts = state_data.groupby("District")["Production"].sum().nlargest(top_n).index.tolist()
    trends = state_data[state_data["District"].isin(top_districts)].groupby(["Year", "District"])["Yield"].mean().reset_index()
    production = state_data.groupby("District")["Production"].sum().reset_index().nlargest(10, "Production")
    return trends, production
