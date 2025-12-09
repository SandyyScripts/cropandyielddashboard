import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

COLORS = {"primary": "#166534", "secondary": "#15803d", "cyan": "#0891b2", "error": "#dc2626"}

def create_correlation_heatmap(corr_df: pd.DataFrame) -> go.Figure:
    fig = px.imshow(corr_df, text_auto=".3f", color_continuous_scale=["#dc2626", "#fef3c7", "#166534"], aspect="auto")
    fig.update_layout(height=250, margin=dict(l=0, r=0, t=20, b=0), coloraxis_showscale=False)
    return fig

def create_bar_chart(df: pd.DataFrame, x: str, y: str, orientation: str = "h") -> go.Figure:
    if df.empty:
        return _empty_figure()
    fig = px.bar(df, x=x, y=y, orientation=orientation, color_discrete_sequence=[COLORS["primary"]])
    fig.update_layout(height=280, margin=dict(l=0, r=0, t=20, b=0), showlegend=False, yaxis_title="")
    return fig

def create_scatter_plot(df: pd.DataFrame, top_n: int = 20) -> go.Figure:
    if df.empty:
        return _empty_figure()
    df_top = df.nlargest(top_n, "Production")
    fig = px.scatter(df_top, x="Area", y="Yield", size="Production", color="Yield", hover_name="District",
                     hover_data={"State": True, "Area": ":.0f", "Production": ":.0f", "Yield": ":.2f"},
                     color_continuous_scale="Greens", size_max=40)
    fig.update_layout(height=280, margin=dict(l=0, r=0, t=20, b=0), showlegend=False,
                      xaxis_title="Avg Area (Ha)", yaxis_title="Avg Yield (T/Ha)",
                      coloraxis_colorbar=dict(title="Yield", thickness=15, len=0.7))
    fig.update_traces(marker=dict(line=dict(width=1, color=COLORS["primary"])))
    return fig

def create_time_series(yearly_df: pd.DataFrame) -> go.Figure:
    if yearly_df.empty:
        return _empty_figure()
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Scatter(x=yearly_df["Year"], y=yearly_df["Area"], name="Area", line=dict(color=COLORS["primary"], width=2)), secondary_y=False)
    fig.add_trace(go.Scatter(x=yearly_df["Year"], y=yearly_df["Production"], name="Production", line=dict(color=COLORS["cyan"], width=2)), secondary_y=False)
    fig.add_trace(go.Scatter(x=yearly_df["Year"], y=yearly_df["Yield"], name="Yield", line=dict(color=COLORS["error"], width=2, dash="dot")), secondary_y=True)
    fig.update_layout(height=250, margin=dict(l=0, r=0, t=20, b=0), legend=dict(orientation="h", y=1.1), hovermode="x unified")
    return fig

def create_line_chart(df: pd.DataFrame, x: str, y: str, color: str) -> go.Figure:
    if df.empty:
        return _empty_figure()
    fig = px.line(df, x=x, y=y, color=color, markers=True, color_discrete_sequence=px.colors.qualitative.Set2)
    fig.update_layout(height=300, margin=dict(l=0, r=0, t=20, b=0), legend=dict(orientation="h", y=-0.15))
    fig.update_xaxes(tickangle=45)
    return fig

def _empty_figure() -> go.Figure:
    fig = go.Figure()
    fig.add_annotation(text="No data available", xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
    fig.update_layout(height=250, margin=dict(l=0, r=0, t=20, b=0))
    return fig
