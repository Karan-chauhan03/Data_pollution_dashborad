import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

# Page config
st.set_page_config(page_title="Pollution Analytics Dashboard", layout="wide")

# Database connection
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "sales_analytics")

@st.cache_resource
def get_engine():
    conn_str = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(conn_str)

def load_data():
    engine = get_engine()
    query = "SELECT * FROM pollution"
    df = pd.read_sql(query, engine)
    df['last_update'] = pd.to_datetime(df['last_update'])
    return df

# Title
st.title("🌍 Air Quality & Pollution Analytics Dashboard")
st.markdown("---")

try:
    df = load_data()

    # Sidebar Filters
    st.sidebar.header("Filters")
    
    # State Filter
    states = ['All'] + sorted(df['state'].unique().tolist())
    selected_state = st.sidebar.selectbox("Select State", states)
    
    # City Filter (Dynamic)
    if selected_state != 'All':
        cities = ['All'] + sorted(df[df['state'] == selected_state]['city'].unique().tolist())
    else:
        cities = ['All'] + sorted(df['city'].unique().tolist())
    selected_city = st.sidebar.selectbox("Select City", cities)

    # Apply Filters
    filtered_df = df.copy()
    if selected_state != 'All':
        filtered_df = filtered_df[filtered_df['state'] == selected_state]
    if selected_city != 'All':
        filtered_df = filtered_df[filtered_df['city'] == selected_city]

    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Avg PM2.5", f"{filtered_df['pm25'].mean():,.2f}")
    with col2:
        st.metric("Avg CO", f"{filtered_df['co'].mean():,.2f}")
    with col3:
        st.metric("Max Risk Score", f"{filtered_df['risk_score'].max():,.2f}")
    with col4:
        st.metric("Total Stations", len(filtered_df))

    st.markdown("---")

    # Charts Row 1
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Average PM2.5 by State")
        state_pm25 = filtered_df.groupby('state')['pm25'].mean().sort_values(ascending=False).reset_index()
        fig_bar = px.bar(state_pm25, x='state', y='pm25', color='pm25', 
                        labels={'pm25': 'Avg PM2.5', 'state': 'State'})
        st.plotly_chart(fig_bar, use_container_width=True)

    with c2:
        st.subheader("Pollutant Distribution (Avg)")
        pollutants = ['co', 'nh3', 'no2', 'ozone', 'pm10', 'pm25', 'so2']
        avg_pollutants = filtered_df[pollutants].mean().reset_index()
        avg_pollutants.columns = ['Pollutant', 'Value']
        fig_pie = px.pie(avg_pollutants, values='Value', names='Pollutant', hole=0.4)
        st.plotly_chart(fig_pie, use_container_width=True)

    # Charts Row 2
    c3, c4 = st.columns(2)

    with c3:
        st.subheader("Risk Score vs PM2.5")
        fig_scatter = px.scatter(filtered_df, x='pm25', y='risk_score', color='state', 
                                hover_data=['city', 'station'], size='pm10')
        st.plotly_chart(fig_scatter, use_container_width=True)

    with c4:
        st.subheader("Top 10 Most Polluted Cities (by Risk Score)")
        top_cities = filtered_df.groupby('city')['risk_score'].mean().sort_values(ascending=False).head(10).reset_index()
        fig_cities = px.bar(top_cities, x='risk_score', y='city', orientation='h', color='risk_score')
        fig_cities.update_layout(yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig_cities, use_container_width=True)

    # Map Visualization
    st.markdown("---")
    st.subheader("Pollution Map (Station Locations)")
    fig_map = px.scatter_mapbox(filtered_df, lat="latitude", lon="longitude", color="risk_score", size="pm25",
                                hover_name="station", hover_data=["city", "state"],
                                color_continuous_scale=px.colors.cyclical.IceFire, size_max=15, zoom=3,
                                mapbox_style="carto-positron")
    st.plotly_chart(fig_map, use_container_width=True)

    # Data Table
    st.markdown("---")
    st.subheader("Raw Data Preview")
    st.dataframe(filtered_df.head(100), use_container_width=True)

except Exception as e:
    st.error(f"Error: {e}")
    st.info("Please ensure the database is setup and populated.")
