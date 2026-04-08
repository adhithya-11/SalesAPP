import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Dashboard", layout="wide")

# ---------------- MINIMAL CSS ----------------
st.markdown("""
<style>

/* Main background */
.main {
    background-color: #f7f9fb;
}

/* KPI Cards */
div[data-testid="metric-container"] {
    background-color: white;
    border: 1px solid #e5e7eb;
    padding: 15px;
    border-radius: 10px;
}

/* Chart Cards */
.chart-card {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
    margin-bottom: 15px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #ffffff;
    border-right: 1px solid #e5e7eb;
}

/* Titles */
h1, h2, h3 {
    color: #111827;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_csv("cleaned_data.csv")
    df['Year'] = pd.to_datetime(df['Year'])
    return df

df = load_data()

# ---------------- CHART STYLE ----------------
def style_chart(fig):
    fig.update_layout(
        template="simple_white",
        margin=dict(l=10, r=10, t=40, b=10)
    )
    return fig

# ---------------- TITLE ----------------
st.title("Sales Dashboard")

# ---------------- FILTERS ----------------
st.sidebar.header("Filters")

country = st.sidebar.multiselect(
    "Country",
    df["Country"].unique(),
    default=df["Country"].unique()
)

product = st.sidebar.multiselect(
    "Product",
    df["Product"].unique(),
    default=df["Product"].unique()
)

year = st.sidebar.multiselect(
    "Year",
    df["Year_only"].unique(),
    default=df["Year_only"].unique()
)

filtered_df = df[
    (df["Country"].isin(country)) &
    (df["Product"].isin(product)) &
    (df["Year_only"].isin(year))
]

# ---------------- KPIs ----------------
total_sales = filtered_df["Amount"].sum()
avg_sales = filtered_df["Amount"].mean()

top_product = (
    filtered_df.groupby("Product")["Amount"]
    .sum()
    .sort_values(ascending=False)
    .index[0]
    if not filtered_df.empty else "N/A"
)

st.markdown("## Key Metrics")

k1, k2, k3 = st.columns(3)
k1.metric("Total Sales", total_sales)
k2.metric("Avg Sales", f"{avg_sales:.2f}")
k3.metric("Top Product", top_product)

st.markdown("---")

# ---------------- ROW 1 ----------------
st.markdown("## Overview")

col1, col2 = st.columns(2)

country_df = filtered_df.groupby("Country")["Amount"].sum().reset_index()

with col1:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_bar = px.bar(country_df, x="Country", y="Amount", color="Country")
    st.plotly_chart(style_chart(fig_bar), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_pie = px.pie(filtered_df, names="Product", values="Amount")
    st.plotly_chart(style_chart(fig_pie), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ROW 2 ----------------
st.markdown("## Trends")

col3, col4 = st.columns(2)

time_df = filtered_df.groupby("Year")["Amount"].sum().reset_index()

with col3:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_line = px.line(time_df, x="Year", y="Amount")
    st.plotly_chart(style_chart(fig_line), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_hist = px.histogram(filtered_df, x="Age", nbins=20)
    st.plotly_chart(style_chart(fig_hist), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ROW 3 ----------------
st.markdown("## Details")

col5, col6 = st.columns(2)

with col5:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_scatter = px.scatter(filtered_df, x="Age", y="Amount", color="Country")
    st.plotly_chart(style_chart(fig_scatter), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col6:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig_box = px.box(filtered_df, x="Product", y="Amount", color="Product")
    st.plotly_chart(style_chart(fig_box), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.caption("Minimal Dashboard UI")