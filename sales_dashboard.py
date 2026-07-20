import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Streamlit Page Config
# -------------------------------
st.set_page_config(page_title="Sales Analytics Dashboard", page_icon="📊", layout="wide")

# Custom CSS for professional dark UI
st.markdown(
    """
    <style>
    body {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stButton>button {
        background-color: #262730;
        color: #fafafa;
        border-radius: 8px;
        border: 1px solid #565656;
    }
    .stMetric {
        background-color: #1e1e1e;
        padding: 10px;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("📊 Sales Analytics Dashboard")

# -------------------------------
# File Upload
# -------------------------------
uploaded_file = st.file_uploader("Upload Sales CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Ensure proper datetime format
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])

    # -------------------------------
    # KPIs
    # -------------------------------
    total_revenue = df['Revenue'].sum()
    avg_order_value = df['Revenue'].mean()
    total_orders = len(df)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"${total_revenue:,.2f}")
    col2.metric("Average Order Value", f"${avg_order_value:,.2f}")
    col3.metric("Total Orders", f"{total_orders:,}")

    # -------------------------------
    # Monthly Sales Chart
    # -------------------------------
    if 'Date' in df.columns:
        df['Month'] = df['Date'].dt.to_period('M').astype(str)
        monthly_sales = df.groupby('Month')['Revenue'].sum().reset_index()

        fig_monthly = px.line(monthly_sales, x='Month', y='Revenue',
                              title="Monthly Sales Trend", markers=True,
                              template="plotly_dark")
        st.plotly_chart(fig_monthly, use_container_width=True)

    # -------------------------------
    # Top Products
    # -------------------------------
    if 'Product' in df.columns:
        top_products = df.groupby('Product')['Revenue'].sum().reset_index().sort_values(by='Revenue', ascending=False).head(10)

        fig_products = px.bar(top_products, x='Product', y='Revenue',
                              title="Top Products by Revenue",
                              template="plotly_dark")
        st.plotly_chart(fig_products, use_container_width=True)

    # -------------------------------
    # Interactive Filters
    # -------------------------------
    st.sidebar.header("Filters")
    if 'Product' in df.columns:
        product_filter = st.sidebar.multiselect("Select Products", df['Product'].unique())
        if product_filter:
            df = df[df['Product'].isin(product_filter)]

    if 'Date' in df.columns:
        date_range = st.sidebar.date_input("Select Date Range", [df['Date'].min(), df['Date'].max()])
        if len(date_range) == 2:
            df = df[(df['Date'] >= pd.to_datetime(date_range[0])) & (df['Date'] <= pd.to_datetime(date_range[1]))]

    st.write("### Filtered Data Preview")
    st.dataframe(df.head(20))
else:
    st.info("Please upload a CSV file to begin analysis.")
