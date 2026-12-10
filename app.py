import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIGURATION
st.markdown("""
<style>

.main {
    background-color: #F5F7FA;
}

h1 {
    color: #17365D;
    font-weight: bold;
}

h2, h3 {
    color: #17365D;
}

[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E0E6ED;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}

[data-testid="stSidebar"] {
    background-color: #EAF0F6;
}

.stButton button {
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)

# TITLE
st.title("📊 SALES PERFORMANCE ANALYTICS")
st.caption("Business Intelligence and Decision Support System")
st.divider()
st.write(
    "Analyze business sales data and support "
    "better business decisions."
)

# LOAD DATASET
st.sidebar.header("Data Management")

uploaded_file = st.sidebar.file_uploader(
    "Upload Sales CSV",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("sales_data_500.csv")
        st.sidebar.success("Sample dataset loaded!")
    except FileNotFoundError:
        st.error("sales_data_500.csv not found.")
        st.stop()

# CHECK REQUIRED COLUMNS
required_columns = [
    "Order_ID", "Date", "Product", "Category",
    "Quantity", "Unit_Price", "Region",
    "Payment_Method", "Customer_Type"
]

missing = [
    col for col in required_columns
    if col not in df.columns
]

if missing:
    st.error("Missing columns: " + ", ".join(missing))
    st.stop()

# DATA PROCESSING
df["Date"] = pd.to_datetime(
    df["Date"], errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["Unit_Price"] = pd.to_numeric(
    df["Unit_Price"], errors="coerce"
)

df = df.dropna(
    subset=[
        "Date", "Product", "Category",
        "Quantity", "Unit_Price"
    ]
)

df = df[
    (df["Quantity"] > 0) &
    (df["Unit_Price"] >= 0)
].copy()

df["Total_Sales"] = (
    df["Quantity"] * df["Unit_Price"]
)

# SIDEBAR FILTERS
st.sidebar.header("Sales Filters")

categories = sorted(df["Category"].unique())

selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

regions = sorted(df["Region"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

filtered = df[
    df["Category"].isin(selected_categories) &
    df["Region"].isin(selected_regions)
].copy()

if filtered.empty:
    st.warning("No sales records match your filters.")
    st.stop()

# CALCULATE ANALYTICS
total_revenue = filtered["Total_Sales"].sum()

total_orders = filtered["Order_ID"].nunique()

total_units = filtered["Quantity"].sum()

average_order = total_revenue / max(total_orders, 1)

# KPI DASHBOARD
st.subheader("Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₱{total_revenue:,.2f}"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Units Sold",
    f"{total_units:,}"
)

col4.metric(
    "Average Order Value",
    f"₱{average_order:,.2f}"
)

st.divider()

# MONTHLY SALES
st.subheader("Monthly Sales Analysis")

filtered["Month"] = (
    filtered["Date"].dt.to_period("M").astype(str)
)

monthly_sales = (
    filtered.groupby("Month")["Total_Sales"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Total_Sales",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# PRODUCT ANALYSIS
st.subheader("Product Performance")

product_sales = (
    filtered.groupby("Product")["Total_Sales"]
    .sum()
    .reset_index()
    .sort_values("Total_Sales", ascending=False)
)

fig2 = px.bar(
    product_sales,
    x="Product",
    y="Total_Sales",
    title="Revenue by Product",
    color="Total_Sales"
)

st.plotly_chart(fig2, use_container_width=True)

# CATEGORY ANALYSIS
st.subheader("Sales by Category")

category_sales = (
    filtered.groupby("Category")["Total_Sales"]
    .sum()
    .reset_index()
)

fig3 = px.pie(
    category_sales,
    names="Category",
    values="Total_Sales",
    title="Revenue Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# REGION ANALYSIS
st.subheader("Regional Sales Performance")

region_sales = (
    filtered.groupby("Region")["Total_Sales"]
    .sum()
    .reset_index()
    .sort_values("Total_Sales", ascending=False)
)

fig4 = px.bar(
    region_sales,
    x="Region",
    y="Total_Sales",
    title="Revenue by Region"
)

st.plotly_chart(fig4, use_container_width=True)

# BUSINESS INSIGHTS
st.divider()
st.header("💡 Business Insights and Recommendations")

# 1. BEST AND LOWEST PERFORMING PRODUCTS

best_product = product_sales.iloc[0]
lowest_product = product_sales.iloc[-1]

# 2. HIGHEST REVENUE CATEGORY

category_rank = category_sales.sort_values(
    "Total_Sales", ascending=False
)

best_category = category_rank.iloc[0]

# 3. BEST PERFORMING REGION

best_region = region_sales.iloc[0]

# 4. HIGHEST SALES MONTH

monthly_rank = monthly_sales.sort_values("Month")

best_month = monthly_rank.loc[
    monthly_rank["Total_Sales"].idxmax()
]

# DISPLAY INSIGHT CARDS

col1, col2 = st.columns(2)

with col1:
    st.success(
        f"🏆 BEST PRODUCT\n\n"
        f"{best_product['Product']}\n\n"
        f"Revenue: ₱{best_product['Total_Sales']:,.2f}"
    )

with col2:
    st.info(
        f"📦 TOP CATEGORY\n\n"
        f"{best_category['Category']}\n\n"
        f"Revenue: ₱{best_category['Total_Sales']:,.2f}"
    )

col3, col4 = st.columns(2)

with col3:
    st.success(
        f"🌍 BEST REGION\n\n"
        f"{best_region['Region']}\n\n"
        f"Revenue: ₱{best_region['Total_Sales']:,.2f}"
    )

with col4:
    st.info(
        f"📅 BEST SALES MONTH\n\n"
        f"{best_month['Month']}\n\n"
        f"Revenue: ₱{best_month['Total_Sales']:,.2f}"
    )

# 5. BUSINESS RECOMMENDATIONS

st.subheader("📋 Recommended Business Actions")

st.write(
    f"1. *Maintain inventory:* "
    f"Ensure sufficient stock of {best_product['Product']} "
    f"because it generates the highest revenue."
)

st.write(
    f"2. *Promote low-performing products:* "
    f"Review the pricing and promotions of "
    f"{lowest_product['Product']} to improve its sales."
)

st.write(
    f"3. *Strengthen regional marketing:* "
    f"Continue effective marketing strategies in "
    f"{best_region['Region']}, the highest-revenue region."
)

st.write(
    f"4. *Focus on successful categories:* "
    f"Maintain product availability and promotions "
    f"for the {best_category['Category']} category."
)

st.write(
    f"5. *Review seasonal performance:* "
    f"Study what contributed to higher sales in "
    f"{best_month['Month']} and consider repeating "
    f"successful business strategies."
)

# 6. MONTHLY SALES TREND INTERPRETATION

st.subheader("📈 Monthly Sales Trend Interpretation")

if len(monthly_rank) >= 2:

    first_month = monthly_rank.iloc[0]
    last_month = monthly_rank.iloc[-1]

    first_sales = first_month["Total_Sales"]
    last_sales = last_month["Total_Sales"]

    if first_sales > 0:
        change = (
            (last_sales - first_sales) / first_sales
        ) * 100

        if change > 0:
            st.success(
                f"Sales increased by {change:.2f}% "
                f"from {first_month['Month']} "
                f"to {last_month['Month']}."
            )

        elif change < 0:
            st.warning(
                f"Sales decreased by {abs(change):.2f}% "
                f"from {first_month['Month']} "
                f"to {last_month['Month']}. "
                f"Review sales and marketing strategies."
            )

        else:
            st.info(
                "Sales remained the same between "
                "the first and last months."
            )

else:
    st.info("Not enough monthly data to compare sales trends.")

st.caption(
    "Note: These recommendations are based on sales revenue "
    "and transaction data, not actual profit or inventory levels."
)

# DOWNLOAD REPORT
st.subheader("Download Sales Report")

csv_file = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sales Report",
    data=csv_file,
    file_name="sales_report.csv",
    mime="text/csv"
)

st.caption(
    "Sales Performance Analytics System | "
    "Business Analytics Academic Project"
)