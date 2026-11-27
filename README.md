
# Credit Card Transaction and Fraud Pattern Analysis

## Project Overview
A data analytics project designed to identify
suspicious credit card transactions using
Python, Oracle SQL and Power BI.

## Technologies
- Python
- Pandas
- NumPy
- Oracle SQL
- Power BI
- Scikit-learn

## Key Features
- Transaction data cleaning
- Exploratory data analysis
- Fraud pattern identification
- Rule-based fraud detection
- SQL transaction analysis
- Interactive Power BI dashboard
- Fraud detection performance evaluation

## Project Type
Individual Academic Project

## Author
Vansh Sirohi



# Credit Card Fraud Analysis & Detection

An end-to-end Credit Card Fraud Analytics project using Python, Oracle SQL, and Streamlit.

## Tech Stack
- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Oracle Database
- Docker
- Streamlit, Plotly

## Dataset
- Total Transactions: 284,807
- Fraud Transactions: 492
- Normal Transactions: 284,315
- Fraud Percentage: 0.1727%

## Features
- Exploratory Data Analysis
- Fraud Pattern Analysis
- Rule-Based Fraud Detection
- Precision, Recall and F1-Score Evaluation
- Oracle SQL Database Integration
- Excel Analytics Reports
- Interactive Streamlit Dashboard

## Dashboard

![Fraud Analytics Dashboard](docs/dashboard.png)

## Run Locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Configure Oracle Database and create a `.env` file using your own credentials.
5. Create the database table using `sql/01_create_tables.sql`.
6. Import the dataset using `src/10_import_to_oracle.py`.
7. Start the dashboard:

   streamlit run dashboard/app.py

## Project Structure

- `src/` - Python analysis and database scripts
- `sql/` - Oracle SQL queries
- `data/` - Dataset storage
- `reports/` - Generated reports
- `dashboard/` - Streamlit dashboard
- `docs/` - Documentation and screenshots

## Results

The dataset contains highly imbalanced transactions, with fraud representing approximately 0.173% of all transactions.

Rule-based fraud detection was evaluated using precision, recall, F1-score and confusion matrices.

## Future Improvements
- Machine Learning Models
- Real-Time Fraud Detection
- Model Comparison
- Automated Alerts
