# Sales Performance Analytics Dashboard

A complete Data Analyst portfolio project using Python and PostgreSQL, featuring an interactive Streamlit dashboard for sales performance analysis.

## Project Overview
This project simulates a retail sales dataset, stores it in a PostgreSQL database, and provides a real-time analytics dashboard with interactive filters for regional, temporal, and category-based analysis.

## Tech Stack
- **Python**: pandas, psycopg2, SQLAlchemy, Streamlit, Plotly
- **Database**: PostgreSQL
- **Data Generation**: Faker library

## Project Structure
```
sales-performance-dashboard/
├── data/               # Generated CSV data
├── scripts/
│   ├── data_generator.py  # Script to generate fake sales data
│   └── db_setup.py        # Script to create DB tables and load data
├── sql/
│   └── schema.sql         # SQL schema definition
├── app.py              # Streamlit dashboard application
├── requirements.txt    # Python dependencies
└── .env                # Database credentials
```

## Setup Instructions

### 1. Prerequisites
- Python 3.8+ installed
- PostgreSQL installed and running locally

### 2. Database Setup
1. Open your PostgreSQL client (pgAdmin or psql).
2. Create a new database:
   ```sql
   CREATE DATABASE sales_analytics;
   ```
3. Update the `.env` file in the project root with your PostgreSQL credentials (user, password, etc.).

### 3. Installation
1. Clone the repository or download the files.
2. Install the required Python libraries:
   ```bash
   pip install -r requirements.txt
   ```

### 4. Data Generation and Loading
1. Generate the synthetic sales data:
   ```bash
   python scripts/data_generator.py
   ```
2. Load the data into your PostgreSQL database:
   ```bash
   python scripts/db_setup.py
   ```

### 5. Run the Dashboard
Start the Streamlit dashboard:
```bash
streamlit run app.py
```
The dashboard will be available at `http://localhost:8501`.

## Dashboard Features
- **Key Metrics**: Total Sales, Total Profit, Order Count, and Profit Margin.
- **Monthly Revenue Trend**: A line chart showing sales over time.
- **Sales by Region**: A donut chart representing regional distribution.
- **Top 10 Products**: A horizontal bar chart of the highest-selling products.
- **Category Performance**: A bubble chart comparing sales vs. profit across categories.
- **Interactive Filters**: Filter by date range, region, and product category.

---
**GitHub Repository Description:**
"Interactive Sales Performance Dashboard built with Python, PostgreSQL, and Streamlit. Features automated data generation, SQL-based data storage, and dynamic visualizations for regional and temporal sales analysis."

**Resume Summary:**
"Built a Sales Analytics Dashboard using Python, PostgreSQL, and Streamlit — deployed locally with interactive filters for regional and temporal analysis."
