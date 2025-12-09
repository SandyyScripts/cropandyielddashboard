import streamlit as st
import folium
from streamlit_folium import st_folium

from utils.data_loader import (
    load_crop_data, load_geojson, get_filter_options,
    get_districts_for_states, filter_data, map_state_to_geojson,
)
from utils.analytics import (
    get_top_producing_districts, calculate_correlation_matrix,
    get_state_yield_summary, get_yearly_aggregates, get_crop_production_trends, get_district_trends,
)
from utils.charts import (
    create_correlation_heatmap, create_bar_chart, create_scatter_plot,
    create_time_series, create_line_chart,
)

st.set_page_config(page_title="Crop Dashboard", page_icon="🌾", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
    .stApp { background-color: #f8fafc; }
    [data-testid="stSidebar"] { background-color: #0f172a; border-right: 1px solid #1e293b; }
    [data-testid="stSidebar"] * { color: #f8fafc !important; }
    
    h1 { color: #166534 !important; font-weight: 700 !important; letter-spacing: -0.5px; }
    h2, h3, h4 { color: #0f172a !important; font-weight: 600 !important; }
    
    /* Glassmorphism Metrics */
    [data-testid="stMetric"] {
        background: rgba(22, 101, 52, 0.15);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(22, 101, 52, 0.2);
        padding: 1.25rem;
        border-radius: 16px;
        transition: transform 0.2s;
    }
    [data-testid="stMetric"]:hover { transform: scale(1.02); border-color: #166534; }
    [data-testid="stMetric"] label { color: #94a3b8 !important; font-size: 0.85rem !important; }
    [data-testid="stMetric"] [data-testid="stMetricValue"] { color: #22c55e !important; font-size: 1.8rem !important; font-weight: 700; }
    
    [data-testid="stSlider"] > div > div > div > div { background-color: #166534 !important; }
    
    /* Primary Action Buttons */
    .stButton > button, .stDownloadButton > button {
        background: linear-gradient(135deg, #166534 0%, #15803d 100%);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: 600;
        padding: 0.5rem 1rem;
        box-shadow: 0 4px 12px rgba(22, 101, 52, 0.2);
        transition: all 0.3s;
    }
    .stButton > button:hover { box-shadow: 0 8px 16px rgba(22, 101, 52, 0.3); transform: translateY(-2px); }
    
    .filter-label { font-size: 0.75rem; font-weight: 700; color: #64748b; letter-spacing: 0.05em; margin-bottom: 0.5rem; }
    .section-title { font-size: 1.1rem; font-weight: 700; color: #0f172a; margin: 1.5rem 0 1rem 0; display: flex; align-items: center; gap: 0.5rem; }
    
    /* Loading overlay for state changes */
    .stApp[data-testid="stAppViewContainer"]::before {
        content: "";
        display: none;
    }
    .stSpinner > div { border-top-color: #166534 !important; }
    
    /* Style the native Streamlit running indicator */
    [data-testid="stStatusWidget"] {
        background: rgba(22, 101, 52, 0.9) !important;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

def fmt(n):
    if n >= 1e9: return f"{n/1e9:.1f}B"
    if n >= 1e6: return f"{n/1e6:.1f}M"
    if n >= 1e3: return f"{n/1e3:.1f}K"
    return f"{n:.0f}"

@st.cache_data
def get_state_bounds(_geo_data, state_geo_name):
    for feature in _geo_data["features"]:
        if feature["properties"]["NAME_1"] == state_geo_name:
            coords = []
            geom = feature["geometry"]
            if geom["type"] == "Polygon":
                coords = geom["coordinates"][0]
            elif geom["type"] == "MultiPolygon":
                for poly in geom["coordinates"]:
                    coords.extend(poly[0])
            if coords:
                lats = [c[1] for c in coords]
                lons = [c[0] for c in coords]
                return [[min(lats), min(lons)], [max(lats), max(lons)]]
    return None

if 'df' not in st.session_state or 'geo_data' not in st.session_state:
    st.markdown("""
    <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:60vh;">
        <div style="width:60px;height:60px;border:6px solid #e2e8f0;border-top:6px solid #166534;border-radius:50%;animation:spin 1s linear infinite;"></div>
        <h2 style="color:#166534;margin-top:2rem;">Loading Dashboard</h2>
    </div>
    <style>@keyframes spin { 100% { transform: rotate(360deg); } }</style>
    """, unsafe_allow_html=True)
    try:
        st.session_state['df'] = load_crop_data()
        st.session_state['geo_data'] = load_geojson()
        st.rerun()
    except Exception as e:
        st.error(f"❌ Failed to load data: {e}")
        st.stop()

df = st.session_state['df']
geo_data = st.session_state['geo_data']

with st.sidebar:
    st.markdown('<h2 style="text-align: center; color: #22c55e; margin-bottom: 0.5rem;">🚜 Crop Dashboard</h2>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #94a3b8; font-size: 0.8rem; margin-bottom: 1.5rem;">Agricultural Analytics</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    page = st.radio("", ["📊 Dashboard", "🌎 Map View"], label_visibility="collapsed")
    page = "Dashboard" if "Dashboard" in page else "Map View"
    st.markdown("---")
    
    st.write("")
    st.write("")
    st.markdown('<p class="filter-label" style="text-align: center;">DATA OVERVIEW</p>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1: st.metric("States", df["State"].nunique())
    with c2: st.metric("Crops", df["Crop"].nunique())
    st.metric("Total Records", fmt(len(df)))

if page == "Dashboard":
    st.markdown("# 🌾 Crop Production & Yield Dashboard")
    st.caption("Analyze agricultural trends across Indian states and districts")
    st.markdown("---")
    st.markdown("### 🔍 Filters")
    
    c1, c2, c3, c4, c5 = st.columns(5)
    options = get_filter_options(df)
    
    with c1:
        st.markdown('<p class="filter-label">STATE</p>', unsafe_allow_html=True)
        sel_states = st.multiselect("State", options["states"], label_visibility="collapsed", placeholder="All")
    with c2:
        st.markdown('<p class="filter-label">DISTRICT</p>', unsafe_allow_html=True)
        districts = get_districts_for_states(df, sel_states) if sel_states else []
        sel_districts = st.multiselect("District", districts, label_visibility="collapsed", placeholder="All")
    with c3:
        st.markdown('<p class="filter-label">CROP</p>', unsafe_allow_html=True)
        sel_crops = st.multiselect("Crop", options["crops"], label_visibility="collapsed", placeholder="All")
    with c4:
        st.markdown('<p class="filter-label">SEASON</p>', unsafe_allow_html=True)
        sel_seasons = st.multiselect("Season", options["seasons"], label_visibility="collapsed", placeholder="All")
    with c5:
        st.markdown('<p class="filter-label">YEAR</p>', unsafe_allow_html=True)
        years = sorted([int(y) for y in df["Year_Numeric"].dropna().unique()])
        sel_years = st.multiselect("Year", years, label_visibility="collapsed", placeholder="All")
    
    fdf = filter_data(df, sel_states or None, sel_districts or None, sel_crops or None, sel_seasons or None, sel_years or None)
    
    if fdf.empty:
        st.warning("⚠️ No data matches your filters.")
        st.stop()
    
    st.success(f"📊 Showing **{len(fdf):,}** records")
    
    st.markdown("---")
    left, right = st.columns(2)
    
    with left:
        st.markdown('<p class="section-title">📊 Correlation Matrix</p>', unsafe_allow_html=True)
        st.plotly_chart(create_correlation_heatmap(calculate_correlation_matrix(fdf)), use_container_width=True, key="corr")
        
        st.markdown('<p class="section-title">🥇 Top Producing Districts</p>', unsafe_allow_html=True)
        top_districts = get_top_producing_districts(fdf, n=8)
        if not top_districts.empty:
            st.plotly_chart(create_bar_chart(top_districts, x="Production", y="Label"), use_container_width=True, key="top_dist")
        
        st.markdown('<p class="section-title">⚡ Yield vs Area</p>', unsafe_allow_html=True)
        agg = fdf.groupby(["State", "District"]).agg({"Area": "mean", "Production": "sum", "Yield": "mean"}).reset_index().dropna()
        if not agg.empty:
            st.plotly_chart(create_scatter_plot(agg), use_container_width=True, key="scatter")
    
    with right:
        st.markdown('<p class="section-title">📈 Time Series Trends</p>', unsafe_allow_html=True)
        yearly = get_yearly_aggregates(fdf)
        if not yearly.empty:
            st.plotly_chart(create_time_series(yearly), use_container_width=True, key="ts")
        
        st.markdown('<p class="section-title">🎯 Yield by State</p>', unsafe_allow_html=True)
        state_yield = get_state_yield_summary(fdf, top_n=10)
        if not state_yield.empty:
            st.plotly_chart(create_bar_chart(state_yield, x="Yield", y="State"), use_container_width=True, key="state_yield")
        
        st.markdown('<p class="section-title">📈 Crop Production Trends</p>', unsafe_allow_html=True)
        crop_trends = get_crop_production_trends(fdf, top_n=5)
        if not crop_trends.empty:
            st.plotly_chart(create_line_chart(crop_trends, x="Year", y="Production", color="Crop"), use_container_width=True, key="crop_trends")

else:
    st.markdown("# 🌎 Geographic Analysis")
    st.caption("Select a state to view district-level production and trends")
    st.markdown("---")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<p class="filter-label">STATE</p>', unsafe_allow_html=True)
        state_options = ["All States"] + sorted(df["State"].dropna().unique().tolist())
        sel_state = st.selectbox("State", state_options, label_visibility="collapsed")
    with c2:
        st.markdown('<p class="filter-label">CROP</p>', unsafe_allow_html=True)
        sel_crop = st.selectbox("Crop", ["All Crops"] + sorted(df["Crop"].dropna().unique().tolist()), label_visibility="collapsed")
    with c3:
        st.markdown('<p class="filter-label">YEAR</p>', unsafe_allow_html=True)
        map_years = sorted([int(y) for y in df["Year_Numeric"].dropna().unique()])
        sel_years_map = st.multiselect("Year", map_years, label_visibility="collapsed", key="map_years", placeholder="All")
    
    mdf = df.copy()
    if sel_years_map:
        mdf = mdf[mdf["Year_Numeric"].isin(sel_years_map)]
    if sel_crop != "All Crops":
        mdf = mdf[mdf["Crop"] == sel_crop]
    if sel_state != "All States":
        mdf = mdf[mdf["State"] == sel_state]
    
    st.markdown("---")
    
    with st.spinner("🗺️ Rendering map..."):
        map_col, detail_col = st.columns([3, 2])
    
    with map_col:
        st.markdown('<p class="section-title">🗺️ India State Map</p>', unsafe_allow_html=True)
        state_yield = mdf.groupby("State_GeoJSON").agg({"Yield": "mean", "Production": "sum", "Area": "sum"}).reset_index()
        state_yield.columns = ["State", "Yield", "Production", "Area"]
        
        state_bounds = None
        sel_state_geo = None
        if sel_state != "All States":
            sel_state_geo = map_state_to_geojson(sel_state)
            state_bounds = get_state_bounds(geo_data, sel_state_geo)
        
        m = folium.Map(location=[22.5937, 78.9629], zoom_start=4, tiles="cartodbpositron")
        if state_bounds:
            m.fit_bounds(state_bounds)
        
        if not state_yield.empty:
            folium.Choropleth(geo_data=geo_data, data=state_yield, columns=["State", "Yield"], key_on="feature.properties.NAME_1", fill_color="YlGn", fill_opacity=0.7, line_opacity=0.3, legend_name="Avg Yield", nan_fill_color="#f1f5f9").add_to(m)
        
        def style_fn(feature):
            if sel_state_geo and feature["properties"]["NAME_1"] == sel_state_geo:
                return {"fillColor": "transparent", "color": "#166534", "weight": 4, "dashArray": ""}
            return {"fillColor": "transparent", "color": "#334155", "weight": 1}
        
        folium.GeoJson(geo_data, style_function=style_fn, tooltip=folium.GeoJsonTooltip(fields=["NAME_1"], aliases=["State: "])).add_to(m)
        st_folium(m, width=None, height=450, returned_objects=[], key=f"map_{sel_state}_{str(sel_years_map)}_{sel_crop}")
    
    with detail_col:
        if sel_state == "All States":
            st.markdown('<p class="section-title">🇮🇳 India Overview</p>', unsafe_allow_html=True)
            m1, m2 = st.columns(2)
            with m1:
                st.metric("Total Area", f"{fmt(mdf['Area'].sum())} Ha")
            with m2:
                st.metric("Total Production", f"{fmt(mdf['Production'].sum())} T")
            st.metric("Avg Yield", f"{mdf['Yield'].mean():.2f} T/Ha")
            st.markdown("---")
            st.markdown("**🏆 Top States**")
            top_states = mdf.groupby("State")["Production"].sum().reset_index().nlargest(5, "Production")
            for i, (_, r) in enumerate(top_states.iterrows(), 1):
                st.write(f"{i}. **{r['State']}**: {fmt(r['Production'])} T")
        else:
            st.markdown(f'<p class="section-title">📍 {sel_state} Details</p>', unsafe_allow_html=True)
            sdata = mdf[mdf["State"] == sel_state]
            if not sdata.empty:
                m1, m2 = st.columns(2)
                with m1:
                    st.metric("Area", f"{fmt(sdata['Area'].sum())} Ha")
                with m2:
                    st.metric("Production", f"{fmt(sdata['Production'].sum())} T")
                st.metric("Avg Yield", f"{sdata['Yield'].mean():.2f} T/Ha")
                st.markdown("---")
                st.markdown("**🏆 Top Districts**")
                for i, (_, r) in enumerate(sdata.groupby("District")["Production"].sum().reset_index().nlargest(5, "Production").iterrows(), 1):
                    st.write(f"{i}. **{r['District']}**: {fmt(r['Production'])} T")
            else:
                st.warning(f"No data for {sel_state}")
    
    if sel_state != "All States":
        st.markdown("---")
        st.markdown(f'<p class="section-title">📋 District Analysis - {sel_state}</p>', unsafe_allow_html=True)
        
        ddata = df[df["State"] == sel_state].copy()
        if sel_crop != "All Crops":
            ddata = ddata[ddata["Crop"] == sel_crop]
        
        if not ddata.empty:
            trends, production = get_district_trends(ddata, sel_state, top_n=5)
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Yield Trends**")
                if not trends.empty:
                    fig = create_line_chart(trends, x="Year", y="Yield", color="District")
                    st.plotly_chart(fig, use_container_width=True, key="trends")
            with col2:
                st.markdown("**Production**")
                if not production.empty:
                    st.plotly_chart(create_bar_chart(production, x="Production", y="District"), use_container_width=True, key="dist_prod")
