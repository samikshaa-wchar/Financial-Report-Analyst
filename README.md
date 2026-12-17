# Financial Report Analyst

A Python-based financial analysis application that extracts financial information from PDF reports, analyzes business performance, and generates interactive dashboards and PDF summaries.

## Project Overview

Financial Report Analyst helps users analyze company financial statements by extracting Revenue, Expenses, and Net Profit from financial PDF reports.

It provides year-over-year comparisons, financial ratios, business insights, and report storage using MySQL.

## Key Features

- Upload and extract financial data from PDF reports.
- Analyze Revenue, Expenses, and Net Profit.
- Calculate Profit Margin and Expense Ratio.
- Perform Year-over-Year (YoY) analysis.
- Visualize financial performance using interactive charts.
- Generate business insights and recommendations.
- Save and retrieve financial reports using MySQL.
- Download financial summaries as PDF.
- Explore sample data using Demo Mode.
- Validate uploaded PDFs and handle missing financial values.

## Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- PDFPlumber
- MySQL
- SQLAlchemy
- PyMySQL
- MySQL Connector
- ReportLab

## Project Structure

```text
Financial-Report-Analyst/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── test_mysql.py
│
├── assets/
│   ├── dashboard.png
│   └── financial_analysis.png
│
└── utils/
    ├── __init__.py
    ├── database.py
    ├── pdf_extractor.py
    └── financial_analysis.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/samikshaa-wchar/Financial-Report-Analyst.git
```

### 2. Navigate to Project Folder

```bash
cd Financial-Report-Analyst
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own MySQL configuration:

```env
DB_HOST=127.0.0.1
DB_PORT=3307
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=financial_report_db
```

Configure your MySQL database before running the application.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Analysis Capabilities

- Revenue Growth Analysis
- Expense Growth Analysis
- Profit Growth Analysis
- Profit Margin Analysis
- Expense Ratio Analysis
- Financial Performance Comparison
- Business Insights

## Security

- Database credentials are stored in environment variables.
- The `.env` file is excluded from Git using `.gitignore`.
- Never upload database passwords or sensitive financial documents.

## Project Status

Developed as a Data Analytics portfolio project.

---

**Financial Report Analyst | Python | SQL | Streamlit | MySQL**

## 📸 Project Screenshots

### Financial Dashboard
![Financial Dashboard](./assets/dashboard.png)

### Financial Analysis
![Financial Analysis](./assets/financial_analysis.png)
