import streamlit as st
import pandas as pd


def reset_filters(min_date, max_date, all_categories, all_statuses,
                  min_price, max_price):

    st.session_state["date_range"] = (min_date, max_date)
    st.session_state["categories"] = all_categories
    st.session_state["price_range"] = (min_price, max_price)
    st.session_state["statuses"] = all_statuses
    st.session_state["search_text"] = ""


def apply_filters(df):

    st.sidebar.title("Dashboard Filters")

    # Original filter options
    all_categories = sorted(
        df["product_category_name"].dropna().unique().tolist()
    )

    all_statuses = sorted(
        df["order_status"].dropna().unique().tolist()
    )

    min_date = df["order_purchase_timestamp"].min().date()
    max_date = df["order_purchase_timestamp"].max().date()

    min_price = float(df["price"].min())
    max_price = float(df["price"].max())

    # Reset Button
    st.sidebar.button(
        "Reset Filters",
        on_click=reset_filters,
        args=(min_date, max_date, all_categories,
              all_statuses, min_price, max_price)
    )

    # Date Filter
    st.sidebar.subheader("Date Range")

    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        key="date_range"
    )

    if len(date_range) == 2:
        start_date, end_date = date_range

        df = df[
            (df["order_purchase_timestamp"] >= pd.Timestamp(start_date)) &
            (df["order_purchase_timestamp"] < pd.Timestamp(end_date) + pd.Timedelta(days=1))
        ]

    # Category Filter
    selected_categories = st.sidebar.multiselect(
        "Select Categories",
        all_categories,
        default=all_categories,
        key="categories"
    )

    df = df[df["product_category_name"].isin(selected_categories)]

    # Price Filter
    st.sidebar.subheader("Price Range")

    price_range = st.sidebar.slider(
        "Select Price Range",
        min_price,
        max_price,
        (min_price, max_price),
        key="price_range"
    )

    df = df[
        (df["price"] >= price_range[0]) &
        (df["price"] <= price_range[1])
    ]

    # Search Filter
    st.sidebar.subheader("Search")

    search_text = st.sidebar.text_input(
        "Search Order ID or Customer City",
        key="search_text"
    )

    if search_text:
        df = df[
            df["order_id"].astype(str).str.contains(
                search_text, case=False, na=False, regex=False
            ) |
            df["customer_city"].astype(str).str.contains(
                search_text, case=False, na=False, regex=False
            )
        ]

    # Order Status Filter
    selected_status = st.sidebar.multiselect(
        "Select Order Status",
        all_statuses,
        default=all_statuses,
        key="statuses"
    )

    df = df[df["order_status"].isin(selected_status)]

    st.sidebar.write("Final rows after all filters:", len(df))

    return df