
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Cart2Insights",
    layout="wide"
)

# Load datasets
path = "/Users/premshahane/Downloads/Cart2Insights/dataset/cleaned_data/"

customers = pd.read_csv(path + "customers.csv")
orders = pd.read_csv(path + "orders.csv")
order_items = pd.read_csv(path + "order_items.csv")
order_payments = pd.read_csv(path + "order_payments.csv")
order_reviews = pd.read_csv(path + "order_reviews.csv")
products = pd.read_csv(path + "products.csv")
sellers = pd.read_csv(path + "sellers.csv")
category_translation = pd.read_csv(path + "category_translation.csv")

# Convert dates
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

# Merge datasets
sales = order_items.merge(
    orders,
    on="order_id",
    how="left"
)

sales = sales.merge(
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left"
)

sales = sales.merge(
    category_translation,
    on="product_category_name",
    how="left"
)

sales = sales.merge(
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left"
)

# Category name
sales["category"] = sales[
    "product_category_name_english"
].fillna(sales["product_category_name"])

# Revenue
sales["revenue"] = (
    sales["price"] + sales["freight_value"]
)

# Sidebar
st.sidebar.title("Cart2Insights")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Business Overview",
        "Sales Analysis",
        "Customer Analysis",
        "Seller & Product Analysis",
        "Delivery Analysis",
        "Customer Experience"
    ],
    key="dashboard_page"
)


# ==================================================
# 1. BUSINESS OVERVIEW
# ==================================================

if page == "Business Overview":

    st.title("Business Overview")

    total_revenue = orders["order_value"].sum()
    total_orders = orders["order_id"].nunique()
    total_customers = customers["customer_unique_id"].nunique()
    total_sellers = sellers["seller_id"].nunique()
    avg_order_value = total_revenue / total_orders
    avg_review = order_reviews["review_score"].mean()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"R$ {total_revenue:,.2f}")
    col2.metric("Total Orders", f"{total_orders:,}")
    col3.metric("Total Customers", f"{total_customers:,}")

    col4, col5, col6 = st.columns(3)

    col4.metric("Total Sellers", f"{total_sellers:,}")
    col5.metric("Average Order Value", f"R$ {avg_order_value:,.2f}")
    col6.metric("Average Review Score", f"{avg_review:.2f}/5")

    st.subheader("Monthly Revenue Trend")

    orders["month"] = orders[
        "order_purchase_timestamp"
    ].dt.to_period("M").astype(str)

    monthly = orders.groupby("month")[
        "order_value"
    ].sum().reset_index()

    fig = px.line(
        monthly,
        x="month",
        y="order_value",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)


# ==================================================
# 2. SALES ANALYSIS
# ==================================================

# ==================================================
# 2. SALES ANALYSIS
# ==================================================

elif page == "Sales Analysis":

    st.title("Sales Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Monthly Revenue Trend")

        monthly = orders.groupby(
            orders["order_purchase_timestamp"].dt.to_period("M")
        ).agg(
            revenue=("order_value", "sum")
        ).reset_index()

        monthly = monthly.rename(
            columns={"order_purchase_timestamp": "month"}
        )

        monthly["month"] = monthly["month"].astype(str)

        fig = px.line(
            monthly,
            x="month",
            y="revenue",
            markers=True
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("Revenue by Category")

        category = sales.groupby(
            "category"
        )["revenue"].sum().nlargest(10).reset_index()

        fig = px.bar(
            category,
            x="category",
            y="revenue"
        )

        st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:

        st.subheader("Top-Selling Products")

        top_products = sales.groupby(
            "product_id"
        )["order_id"].count().nlargest(10).reset_index()

        fig = px.bar(
            top_products,
            x="product_id",
            y="order_id"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col4:

        st.subheader("Sales by Location")

        location = sales.groupby(
            "customer_state"
        )["revenue"].sum().nlargest(10).reset_index()

        fig = px.bar(
            location,
            x="customer_state",
            y="revenue"
        )

        st.plotly_chart(fig, use_container_width=True)


# ==================================================
# 3. CUSTOMER ANALYSIS
# ==================================================

elif page == "Customer Analysis":

    st.title("Customer Analysis")

    customer_orders = orders.groupby(
        "customer_unique_id"
    )["order_id"].nunique()

    repeat = (customer_orders > 1).sum()
    new = (customer_orders == 1).sum()

    col1, col2 = st.columns(2)

    col1.metric("Repeat Customers", repeat)
    col2.metric("New Customers", new)

    col3, col4 = st.columns(2)

    with col3:

        st.subheader("Customer Distribution")

        distribution = customers.groupby(
            "customer_state"
        )["customer_unique_id"].nunique().reset_index()

        fig = px.bar(
            distribution,
            x="customer_state",
            y="customer_unique_id"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col4:

        st.subheader("Repeat vs New Customers")

        customer_type = pd.DataFrame({
            "Type": ["Repeat", "New"],
            "Customers": [repeat, new]
        })

        fig = px.pie(
            customer_type,
            names="Type",
            values="Customers"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Spending")

    spending = orders.groupby(
        "customer_unique_id"
    )["order_value"].sum().reset_index()

    fig = px.histogram(
        spending,
        x="order_value",
        nbins=30
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top Customers")

    top_customers = spending.nlargest(10, "order_value")

    st.dataframe(top_customers, use_container_width=True)


# ==================================================
# 4. SELLER & PRODUCT ANALYSIS
# ==================================================

elif page == "Seller & Product Analysis":

    st.title("Seller & Product Analysis")

    seller_sales = sales.groupby(
        "seller_id"
    )["revenue"].sum().reset_index()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Top Sellers")

        top_sellers = seller_sales.nlargest(10, "revenue")

        fig = px.bar(
            top_sellers,
            x="seller_id",
            y="revenue"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("Category Performance")

        category = sales.groupby(
            "category"
        )["revenue"].sum().nlargest(10).reset_index()

        fig = px.bar(
            category,
            x="category",
            y="revenue"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Seller Revenue")

    st.dataframe(
        seller_sales.sort_values(
            "revenue", ascending=False
        ).head(15),
        use_container_width=True
    )

    st.subheader("Seller Ratings")

    seller_reviews = sales[
        ["seller_id", "order_id"]
    ].drop_duplicates().merge(
        order_reviews[["order_id", "review_score"]],
        on="order_id",
        how="inner"
    )

    ratings = seller_reviews.groupby(
        "seller_id"
    )["review_score"].mean().reset_index()

    st.dataframe(
        ratings.sort_values(
            "review_score", ascending=False
        ).head(15),
        use_container_width=True
    )


# ==================================================
# 5. DELIVERY ANALYSIS
# ==================================================


elif page == "Delivery Analysis":

    st.title("Delivery Analysis")

    delivered = orders[
        orders["order_status"] == "delivered"
    ].copy()

    # Merge customer state
    delivered = delivered.merge(
        customers[["customer_id", "customer_state"]],
        on="customer_id",
        how="left"
    )

    # Average delivery time
    avg_delivery = delivered["delivery_days"].mean()

    # On-time and delayed orders
    on_time = (
        delivered["delivery_delay"] <= 0
    ).sum()

    delayed = (
        delivered["delivery_delay"] > 0
    ).sum()

    # Metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Average Delivery Time", f"{avg_delivery:.2f} Days")
    col2.metric("On-Time Orders", on_time)
    col3.metric("Delayed Orders", delayed)

    col4, col5 = st.columns(2)

    # On-Time vs Delayed Orders
    with col4:

        st.subheader("On-Time vs Delayed Orders")

        delivery_status = pd.DataFrame({
            "Status": ["On-Time", "Delayed"],
            "Orders": [on_time, delayed]
        })

        fig = px.pie(
            delivery_status,
            names="Status",
            values="Orders"
        )

        st.plotly_chart(fig, use_container_width=True)

    # Delivery by Location
    with col5:

        st.subheader("Delivery by Location")

        location = delivered.groupby(
            "customer_state"
        )["delivery_days"].mean().reset_index()

        fig = px.bar(
            location,
            x="customer_state",
            y="delivery_days",
            labels={
                "customer_state": "State",
                "delivery_days": "Average Delivery Days"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    # Delivery Delay vs Review Score
    st.subheader("Delivery Delay vs Review Score")

    delivery_reviews = delivered[
        ["order_id", "delivery_delay"]
    ].merge(
        order_reviews[["order_id", "review_score"]],
        on="order_id",
        how="inner"
    )

    fig = px.scatter(
        delivery_reviews,
        x="delivery_delay",
        y="review_score",
        labels={
            "delivery_delay": "Delivery Delay (Days)",
            "review_score": "Review Score"
        }
    )

    st.plotly_chart(fig, use_container_width=True)


# ==================================================
# 6. CUSTOMER EXPERIENCE
# ==================================================

elif page == "Customer Experience":

    st.title("Customer Experience")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Review Score Distribution")

        review_distribution = order_reviews[
            "review_score"
        ].value_counts().sort_index().reset_index()

        review_distribution.columns = ["Rating", "Count"]

        fig = px.bar(
            review_distribution,
            x="Rating",
            y="Count"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("Reviews by Category")

        review_category = sales[
            ["order_id", "category"]
        ].drop_duplicates().merge(
            order_reviews[["order_id", "review_score"]],
            on="order_id",
            how="inner"
        )

        category_reviews = review_category.groupby(
            "category"
        )["review_score"].mean().nlargest(10).reset_index()

        fig = px.bar(
            category_reviews,
            x="category",
            y="review_score"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Rating vs Delivery Performance")

    delivery_reviews = orders[
        ["order_id", "delivery_delay"]
    ].merge(
        order_reviews[["order_id", "review_score"]],
        on="order_id",
        how="inner"
    )

    fig = px.scatter(
        delivery_reviews,
        x="delivery_delay",
        y="review_score"
    )

    st.plotly_chart(fig, use_container_width=True)
