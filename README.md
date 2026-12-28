# E-commerce Sales Dashboard

## Project Overview
This project is an interactive E-commerce Sales Dashboard developed using Python and Streamlit.

It analyzes Brazilian e-commerce data to understand sales performance, customer activity, product categories, order status and other business insights.

## Dataset Information
- **Dataset Name:** Brazilian E-Commerce Public Dataset by Olist
- **Source:** [Kaggle – Olist Brazilian E-Commerce Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **Dataset Period:** 2016–2018
- **License:** CC BY-NC-SA 4.0

The dataset contains information about orders, customers, products, sellers, payments and reviews.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Plotly

## Dashboard Features
- Total Orders
- Total Customers
- Total Products
- Total Sellers
- Interactive date range filter
- Product category filter
- Price range slider
- Order status filter
- Search by Order ID or Customer City
- Reset Filters option

## Visualizations
The dashboard includes 10 chart types:

1. Bar Chart
2. Pie Chart
3. Line Chart
4. Histogram
5. Scatter Plot
6. Box Plot
7. Heatmap
8. Area Chart
9. Count Plot
10. Violin Plot

## Project Structure

```text
dashboard_project/
├── data/
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── analysis.py
├── charts.py
├── filters.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Running

1. Install Python 3.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit dashboard:

```bash
streamlit run app.py
```

4. Open the local URL shown in the terminal.

## Project Insights

- Most popular product category: cama_mesa_banho.
- Most commonly used payment method: credit_card.
- Highest combined monthly orders: August.
- Highest combined monthly sales: May.
- São Paulo (SP) has the highest number of orders.

## Project Objective

The main objective is to transform raw e-commerce data into meaningful visual insights through an interactive dashboard.
