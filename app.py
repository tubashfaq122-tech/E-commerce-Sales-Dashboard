import streamlit as st
import pandas as pd
from charts import show_charts
from filters import apply_filters

st.set_page_config(
    page_title="E-commerce Sales Dashboard",
    layout="wide"
)

st.title("🛒 E-commerce Sales Dashboard")
st.write("Brazilian E-commerce Data Analysis")

@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/final_ecommerce.csv",
        parse_dates=["order_purchase_timestamp"]
    )
    return df

df = load_data()

# Apply Filters
filtered_df = apply_filters(df)

# Dashboard KPIs
st.subheader("Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Orders", filtered_df["order_id"].nunique())

with col2:
    st.metric("Total Customers", filtered_df["customer_unique_id"].nunique())

with col3:
    st.metric("Total Products", filtered_df["product_id"].nunique())

with col4:
    st.metric("Total Sellers", filtered_df["seller_id"].nunique())

st.divider()

# Display Charts
if not filtered_df.empty:
    show_charts(filtered_df)
else:
    st.warning("No data found. Please change your filters.")