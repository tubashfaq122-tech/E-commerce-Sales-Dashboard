import streamlit as st
import pandas as pd
import plotly.express as px
 
def show_charts(df):

    st.header("E-commerce Sales Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top 10 Product Categories")

        category_data = df["product_category_name"].value_counts().head(10).reset_index()
        category_data.columns = ["Category", "Orders"]

        fig1 = px.bar(
            category_data,
            x="Category",
            y="Orders",
            title="Top 10 Product Categories",
            color="Category"
        )

        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("Order Status Distribution")

        status_data = df["order_status"].value_counts().reset_index()
        status_data.columns = ["Status", "Count"]

        fig2 = px.pie(
            status_data,
            names="Status",
            values="Count",
            title="Order Status Distribution"
        )

        st.plotly_chart(fig2, use_container_width=True)  
     
        

    
            # Second Row: Line Chart and Histogram
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Monthly Orders Trend")

        monthly_data = df.groupby("purchase_month")["order_id"].nunique().reset_index()

        fig3 = px.line(
            monthly_data,
            x="purchase_month",
            y="order_id",
            markers=True,
            title="Monthly Orders Trend",
            labels={"purchase_month": "Month", "order_id": "Total Orders"}
        )

        st.plotly_chart(fig3, use_container_width=True)

    with col2:
        st.subheader("Product Price Distribution")

        fig4 = px.histogram(
            df,
            x="price",
            nbins=30,
            title="Distribution of Product Prices",
            labels={"price": "Product Price"}
        )

        st.plotly_chart(fig4, use_container_width=True)
        
           # Third Row: Scatter Chart and Box Chart
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Product Price vs Freight Value")

        fig5 = px.scatter(
            df.dropna(subset=["price", "freight_value"]),
            x="price",
            y="freight_value",
            title="Product Price vs Freight Value",
            labels={
                "price": "Product Price",
                "freight_value": "Freight Value"
            }
        )

        st.plotly_chart(fig5, use_container_width=True)

    with col2:
        st.subheader("Product Price by Category")

        box_data = df[
            df["product_category_name"].isin(
                df["product_category_name"].value_counts().head(5).index
            )
        ]

        fig6 = px.box(
            box_data,
            x="product_category_name",
            y="price",
            title="Product Price Distribution by Category",
            labels={
                "product_category_name": "Product Category",
                "price": "Product Price"
            }
        )

        st.plotly_chart(fig6, use_container_width=True)
    

    
           # Fourth Row: Heatmap and Area Chart
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Numerical Data Correlation")

        numerical_data = df[
            ["price", "freight_value", "payment_value",
             "payment_installments", "product_weight_g"]
        ]

        correlation = numerical_data.corr()

        fig7 = px.imshow(
            correlation,
            text_auto=True,
            color_continuous_scale="RdBu_r",
            title="Correlation Heatmap"
        )

        st.plotly_chart(fig7, use_container_width=True)

    with col2:
        st.subheader("Monthly Sales Trend")

        monthly_sales = df.groupby("purchase_month")["price"].sum().reset_index()

        fig8 = px.area(
            monthly_sales,
            x="purchase_month",
            y="price",
            title="Monthly Sales Trend",
            labels={
                "purchase_month": "Month",
                "price": "Total Sales"
            }
        )

        st.plotly_chart(fig8, use_container_width=True) 
    
        # Fifth Row: Count Plot and Violin Chart
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Number of Orders by Status")

        count_data = df.drop_duplicates("order_id")

        fig9 = px.histogram(
            count_data,
            x="order_status",
            color="order_status",
            title="Order Status Count",
            labels={"order_status": "Order Status"}
        )

        st.plotly_chart(fig9, use_container_width=True)

    with col2:
        st.subheader("Product Price Distribution by Category")

        violin_data = df[
            df["product_category_name"].isin(
                df["product_category_name"].value_counts().head(5).index
            )
        ]

        fig10 = px.violin(
            violin_data,
            x="product_category_name",
            y="price",
            box=True,
            title="Product Price Distribution by Category",
            labels={
                "product_category_name": "Product Category",
                "price": "Product Price"
            }
        )

        st.plotly_chart(fig10, use_container_width=True)
       
    