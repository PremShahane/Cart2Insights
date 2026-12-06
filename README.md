# Cart2Insights – E-Commerce Data Analytics Project

An end-to-end E-Commerce Data Analytics project that transforms raw transactional data into meaningful business insights using Python, SQL, MySQL, Pandas, and Streamlit.

The project focuses on analyzing sales performance, customer behavior, seller performance, product categories, delivery operations, and customer satisfaction to support data-driven business decisions.

---

## 1. Project Overview

Cart2Insights is an E-Commerce analytics solution built using an Olist-style Brazilian E-Commerce dataset.

The project involves data cleaning, exploratory data analysis (EDA), feature engineering, statistical hypothesis testing, database integration, and interactive dashboard development.

The primary objective is to identify business trends, understand customer purchasing patterns, evaluate operational performance, and generate actionable business recommendations.

## 2. Project Objectives

- Analyze overall business and sales performance.
- Identify monthly revenue trends and top-performing product categories.
- Understand customer purchasing behavior and repeat purchases.
- Evaluate seller performance and product contribution.
- Analyze delivery performance and identify delayed orders.
- Understand the relationship between delivery delays and customer satisfaction.
- Build an interactive business intelligence dashboard.
- Generate actionable business insights using data analysis.

## 3. Technologies Used

| Technology       | Purpose                        |
| ---------------- | ------------------------------ |
| Python           | Data analysis and processing   |
| Pandas           | Data cleaning and manipulation |
| NumPy            | Numerical operations           |
| Matplotlib       | Data visualization             |
| Seaborn          | Statistical visualization      |
| Plotly           | Interactive charts             |
| SciPy            | Statistical hypothesis testing |
| SQL              | Data querying and analysis     |
| MySQL            | Database management            |
| SQLAlchemy       | Python-MySQL integration       |
| Streamlit        | Interactive dashboard          |
| Jupyter Notebook | Exploratory data analysis      |
| VS Code          | Development environment        |

## 4. Dataset Description

The project uses an Olist Brazilian E-Commerce dataset containing multiple interconnected CSV files.

The dataset consists of the following tables:

| Dataset              | Description                           |
| -------------------- | ------------------------------------- |
| customers            | Customer information and location     |
| orders               | Order details, status, and timestamps |
| order_items          | Products purchased in each order      |
| order_payments       | Payment information                   |
| order_reviews        | Customer reviews and ratings          |
| products             | Product details and categories        |
| sellers              | Seller information and location       |
| category_translation | Product category translations         |
| geolocation          | Geographical coordinates              |

## 5. Project Workflow

The project follows an end-to-end data analytics workflow.

**Step 1: Data Loading**

- Imported raw CSV datasets using Pandas.
- Loaded multiple datasets into a structured dictionary.
- Inspected dataset dimensions, column names, and data types.

**Step 2: Data Cleaning**

- Handled missing values.
- Removed duplicate records where appropriate.
- Standardized categorical values.
- Converted date columns into datetime format.
- Checked data consistency and data types.

**Step 3: Exploratory Data Analysis (EDA)**

- Analyzed numerical and categorical variables.
- Studied distributions and outliers.
- Identified patterns in revenue, orders, customers, and products.
- Created visualizations to understand business trends.

**Step 4: Feature Engineering**

Created additional analytical features, including:

- Delivery Days
- Delivery Delay
- Customer Order Count
- Order Value
- Average Order Value
- Repeat Customer Indicator
- Seller Revenue
- Seller Order Count

**Step 5: Statistical Analysis**

Performed statistical hypothesis testing to investigate business questions.

- Independent Sample T-Test
- ANOVA (Analysis of Variance)
- Comparison of customer review scores.
- Analysis of delivery performance and customer satisfaction.

**Step 6: Database Integration**

- Created a MySQL database named `cart2insights`.
- Connected Python with MySQL using SQLAlchemy.
- Stored processed datasets in MySQL tables.
- Used SQL for structured data analysis.

**Step 7: Dashboard Development**

Developed an interactive Streamlit dashboard to present business performance and analytical findings.

## 6. Dashboard Features

The dashboard contains six major analytical sections.

### 1. Business Overview

- Total Revenue
- Total Orders
- Total Customers
- Total Sellers
- Average Order Value
- Average Review Score
- Monthly Revenue Trend

### 2. Sales Analysis

- Monthly Revenue Trend
- Revenue by Product Category
- Top-Selling Products
- Sales by Location

### 3. Customer Analysis

- New vs Repeat Customers
- Customer Distribution
- Customer Spending
- Top Customers

### 4. Seller & Product Analysis

- Top Sellers
- Category Performance
- Seller Revenue
- Seller Ratings

### 5. Delivery Analysis

- Average Delivery Time
- On-Time Orders
- Delayed Orders
- Delivery Performance by Location
- Delivery Delay vs Review Score

### 6. Customer Experience

- Review Score Distribution
- Reviews by Product Category
- Rating vs Delivery Performance

## 7. Key Business Findings

The project uses Exploratory Data Analysis (EDA) and statistical hypothesis testing to identify business patterns, understand operational performance, and generate actionable business recommendations.

### 1. Delivery Delay vs Customer Satisfaction

**Business Question:** Do delayed orders receive significantly different review scores compared to orders delivered exactly on their estimated delivery date?

**Statistical Test:** Independent Two-Sample T-Test (Welch's T-Test)

**Results:**
- T-statistic: `-44.1021`
- P-value: `8.6373 × 10⁻³⁰⁵`
- Significance Level: `0.05`

**Conclusion:**

The p-value is significantly lower than 0.05. Therefore, the null hypothesis is rejected.

There is a statistically significant difference in customer review scores between delayed orders and orders delivered exactly on their estimated delivery date.

**Business Impact:**

Delivery performance is associated with customer satisfaction. Delayed deliveries may negatively affect the customer experience.

**Business Recommendations:**
- Improve delivery partner performance.
- Monitor delayed shipments.
- Optimize shipping routes.
- Provide customers with timely delivery updates.



---

### 2. Product Category vs Order Value

**Business Question:** Do different product categories have significantly different average order values?

**Statistical Test:** One-Way ANOVA

**Results:**
- F-statistic: `156.1708`
- P-value: `Below numerical precision (reported as 0.0)`
- Significance Level: `0.05`

**Conclusion:**

The p-value is significantly lower than 0.05. Therefore, the null hypothesis is rejected.

At least one product category has a significantly different mean category-level order value.

**Business Impact:**

Product categories do not necessarily contribute equally to order value. Understanding these differences can help businesses optimize category-level strategies.

**Business Recommendations:**
- Identify high-value product categories.
- Develop category-specific promotional strategies.
- Optimize inventory allocation.
- Evaluate pricing and product assortment.

---

### 3. Payment Type vs Order Status

**Business Question:** Is there a significant association between payment methods and order status?

**Statistical Test:** Chi-Square Test of Independence

**Results:**
- Chi-Square Statistic: `940.9078`
- P-value: `4.4163 × 10⁻¹⁸⁰`
- Significance Level: `0.05`

**Conclusion:**

The p-value (4.4163 × 10⁻¹⁸⁰) is significantly lower than the significance level of 0.05. Therefore, we reject the null hypothesis (H₀).

There is a statistically significant association between payment methods and order status. This indicates that payment method and order status are not independent of each other.

Business Insight:

Payment methods are significantly associated with order outcomes. The company should further investigate which payment methods have higher cancellation rates and identify potential payment-related issues to improve order completion rates and customer experience.

## 8. Project Structure

```text
Cart2Insights/
│
├── dataset/
│   ├── raw_data/
│   │
│   └── cleaned_data/
│       ├── customers.csv
│       ├── orders.csv
│       ├── order_items.csv
│       ├── order_payments.csv
│       ├── order_reviews.csv
│       ├── products.csv
│       ├── sellers.csv
│       ├── category_translation.csv
│       └── geolocation.csv
│
├── notebooks/
│   └── All_Stage.ipynb
│
├── streamlit/
│   └── app.py
│
├── README.md
└── requirements.txt
```

## 9. Project Setup and Installation

### Prerequisites

Install the following before running the project:

- Python 3.9 or above
- MySQL Server
- VS Code or Jupyter Notebook
- Git

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

Navigate to the project directory:

```bash
cd Cart2Insights
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate the environment on macOS/Linux:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively, install the main packages:

```bash
pip install pandas numpy matplotlib seaborn plotly scipy streamlit sqlalchemy pymysql jupyter
```

### Step 4: Configure MySQL

Start your MySQL server and create the database:

```sql
CREATE DATABASE cart2insights;
```

Configure your database connection in the Python application.

Use environment variables for database credentials rather than hardcoding passwords.

### Step 5: Run the Jupyter Notebook

Open VS Code and execute:

```bash
jupyter notebook
```

Run the data loading, cleaning, EDA, feature engineering, and statistical analysis steps.

### Step 6: Run the Streamlit Dashboard

Navigate to the Streamlit directory:

```bash
cd streamlit
```

Start the dashboard:

```bash
streamlit run app.py
```

The dashboard will open in your default browser.

## 10. Business Value

Cart2Insights demonstrates how raw E-Commerce data can be transformed into meaningful business intelligence.

The analysis helps businesses:

- Make informed sales and marketing decisions.
- Understand customer purchasing patterns.
- Improve customer retention strategies.
- Identify high-performing sellers and products.
- Improve delivery operations.
- Monitor customer satisfaction.
- Make data-driven operational decisions.

## 11. Future Enhancements

- Implement sales forecasting using Machine Learning.
- Develop customer segmentation using clustering.
- Build a customer churn prediction model.
- Implement automated data pipelines.
- Deploy the Streamlit dashboard to a cloud platform.
- Add automated business insight generation.

## 12. Author

**Prem Shahane**

B.Tech – Information Technology

GitHub: [https://github.com/PremShahane](https://github.com/PremShahane)

LinkedIn: [Prem Shahane](https://www.linkedin.com/in/prem-shahane-6271a2294/)

---

**Cart2Insights – Turning E-Commerce Data into Business Insights.**
