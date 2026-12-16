import streamlit as st
import pandas as pd
import plotly.express as px

from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

from utils.pdf_extractor import extract_text_from_pdf
from utils.financial_analysis import extract_financial_values
from utils.database import save_financial_report, get_all_financial_reports
def generate_pdf_report(financial_data):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph("Financial Report Analyst", styles["Title"])
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("Financial Performance Report", styles["Heading2"])
    )

    elements.append(Spacer(1, 15))

    data = [
        ["Financial Metric", "Amount"],
        ["Revenue", f"Rs. {financial_data['Revenue']:,.2f}"],
        ["Expenses", f"Rs. {financial_data['Expenses']:,.2f}"],
        ["Net Profit", f"Rs. {financial_data['Profit']:,.2f}"],
        ["Profit Margin", f"{financial_data['Profit Margin']}%"]
    ]

    table = Table(data)

    table.setStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ])

    elements.append(table)

    doc.build(elements)

    buffer.seek(0)

    return buffer
st.set_page_config(
    page_title="Financial Report Analyst",
    page_icon="📊",
    layout="wide"
)
st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

h1 {
    color: #1e293b;
    font-weight: 700;
}

h2, h3 {
    color: #334155;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.05);
}

[data-testid="stSidebar"] {
    background-color: #eef2ff;
}

</style>
""", unsafe_allow_html=True)

st.title("📊 Financial Report Analyst")
st.markdown("### Analyze Financial Reports & Discover Business Insights")

# SIDEBAR
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Financial Analysis",
        "Business Insights",
        "Saved Reports"
    ]
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Financial Report (PDF)",
    type=["pdf"]
)

use_demo_data = st.sidebar.checkbox("Use Demo Data (Practice)")

# FINANCIAL DATA
financial_data = None
extracted_text = ""

if use_demo_data:

    financial_data = {
        "Revenue": 500000,
        "Expenses": 300000,
        "Profit": 200000,
        "Profit Margin": 40.0
    }

    st.sidebar.success("Demo Data Activated!")

elif uploaded_file is not None:

    try:
        extracted_text = extract_text_from_pdf(uploaded_file)

        if extracted_text.strip():

            financial_data = extract_financial_values(extracted_text)

            st.sidebar.success("PDF extracted successfully!")

        else:
            st.error("No readable text found in PDF.")

    except ValueError as e:

        st.error(f"Financial Data Error: {e}")

    except Exception as e:

        st.error(f"PDF Processing Error: {e}")
# SHOW RESULTS
if financial_data is not None:
    # SAVE REPORT TO MYSQL
        # SAVE REPORT TO MYSQL
    if uploaded_file is not None and not use_demo_data:

        company_name = st.text_input(
            "Enter Company Name",
            value="Unknown Company"
        )

        if st.button("Save Report to MySQL"):

            result = save_financial_report(
                financial_data,
                company_name
            )

            if result is True:
                st.success(
                    "Financial Report Saved to MySQL Successfully!"
                )

            elif result == "duplicate":
                st.warning(
                    "This financial report already exists in the database!"
                )

            else:
                st.error(
                    "Unable to save Financial Report to MySQL."
                )

    revenue = financial_data["Revenue"]
    expenses = financial_data["Expenses"]
    profit = financial_data["Profit"]
    margin = financial_data["Profit Margin"]
    # DASHBOARD
    if page == "Dashboard":

        st.subheader("Financial Dashboard")
        st.subheader("Financial KPIs")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Revenue", f"₹{revenue:,.2f}")
        col2.metric("Total Expenses", f"₹{expenses:,.2f}")
        col3.metric("Net Profit", f"₹{profit:,.2f}")

        st.metric("Profit Margin", f"{margin}%")

        st.subheader("Financial Performance Analysis")

        chart_data = pd.DataFrame({
            "Category": ["Revenue", "Expenses", "Profit"],
            "Amount": [revenue, expenses, profit]
        })

        fig = px.bar(
            chart_data,
            x="Category",
            y="Amount",
            color="Category",
            text="Amount",
            title="Revenue vs Expenses vs Profit"
        )

        st.plotly_chart(fig, use_container_width=True)

        if extracted_text:
            with st.expander("View Extracted PDF Text"):
                st.text_area(
                    "Financial Report",
                    extracted_text,
                    height=400
                )

    # FINANCIAL ANALYSIS
        # FINANCIAL ANALYSIS
    elif page == "Financial Analysis":

        st.subheader("Financial Analysis")

        if revenue > 0:

            expense_ratio = (expenses / revenue) * 100

            col1, col2 = st.columns(2)

            col1.metric("Expense Ratio", f"{expense_ratio:.2f}%")
            col2.metric("Profit Margin", f"{margin}%")

            st.divider()

            col3, col4 = st.columns(2)

            col3.metric(
                "Net Profit Ratio",
                f"{(profit / revenue) * 100:.2f}%"
            )

            col4.metric(
                "Savings",
                f"₹{revenue - expenses:,.2f}"
            )

                        # PROFESSIONAL FINANCIAL PERFORMANCE CHART

            st.divider()
            st.subheader("Financial Performance Visualization")

            col1, col2 = st.columns(2)

            # Revenue vs Expenses vs Profit Chart

            analysis_data = pd.DataFrame({
                "Metric": ["Revenue", "Expenses", "Net Profit"],
                "Amount": [revenue, expenses, profit]
            })

            with col1:

                fig = px.bar(
                    analysis_data,
                    x="Metric",
                    y="Amount",
                    text="Amount",
                    title="Revenue vs Expenses vs Net Profit",
                    labels={
                        "Metric": "Financial Metric",
                        "Amount": "Amount (₹)"
                    },
                    template="plotly_white"
                )

                fig.update_traces(
                    texttemplate="₹%{y:,.0f}",
                    textposition="outside"
                )

                fig.update_layout(
                    yaxis_title="Amount (₹)",
                    xaxis_title="",
                    showlegend=False
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            # Expense vs Profit Distribution

            with col2:

                if expenses >= 0 and profit >= 0 and (expenses + profit) > 0:

                    pie_data = pd.DataFrame({
                        "Category": ["Expenses", "Net Profit"],
                        "Amount": [expenses, profit]
                    })

                    pie_fig = px.pie(
                        pie_data,
                        names="Category",
                        values="Amount",
                        title="Revenue Distribution",
                        hole=0.55,
                        template="plotly_white"
                    )

                    pie_fig.update_traces(
                        textinfo="label+percent",
                        hovertemplate="%{label}: ₹%{value:,.2f}<extra></extra>"
                    )

                    st.plotly_chart(
                        pie_fig,
                        use_container_width=True
                    )

                else:

                    st.info(
                        "Revenue distribution chart is unavailable "
                        "because expenses or profit values are negative."
                    )

            
            # EXPENSE VS PROFIT PIE CHART

            pie_data = pd.DataFrame({
                "Category": ["Expenses", "Net Profit"],
                "Amount": [expenses, profit]
            })

            pie_fig = px.pie(
                pie_data,
                names="Category",
                values="Amount",
                title="Expense vs Profit Distribution",
                hole=0.4
            )

            st.plotly_chart(pie_fig, use_container_width=True)

            # YEAR OVER YEAR ANALYSIS

            st.divider()
            st.subheader("Year-over-Year Growth Analysis")

            previous_revenue = financial_data.get("Previous Revenue", 0)
            previous_expenses = financial_data.get("Previous Expenses", 0)
            previous_profit = financial_data.get("Previous Profit", 0)

            revenue_growth = financial_data.get("Revenue Growth", 0)
            expense_growth = financial_data.get("Expense Growth", 0)
            profit_growth = financial_data.get("Profit Growth", 0)
            margin_improvement = financial_data.get("Margin Improvement", 0)

            if previous_revenue > 0:

                expense_ratio_improvement = financial_data.get(
                "Expense Ratio Improvement", 0
           )

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                "Revenue Growth",
                f"{revenue_growth}%"
           )

                col2.metric(
                "Expense Growth",
                f"{expense_growth}%"
           )  

                col3.metric(
                "Profit Growth",
                f"{profit_growth}%"
           )   

                col4.metric(
                "Expense Ratio Improvement",
                f"{expense_ratio_improvement} percentage points"
            )

                st.metric(
                    "Profit Margin Improvement",
                    f"{margin_improvement} percentage points"
                )

                                # PROFESSIONAL YEAR-WISE COMPARISON

                st.subheader("Year-wise Financial Performance")

                comparison_data = pd.DataFrame({
                    "Financial Metric": [
                        "Revenue",
                        "Expenses",
                        "Net Profit",
                        "Revenue",
                        "Expenses",
                        "Net Profit"
                    ],
                    "Amount": [
                        previous_revenue,
                        previous_expenses,
                        previous_profit,
                        revenue,
                        expenses,
                        profit
                    ],
                    "Financial Year": [
                        "Previous Year",
                        "Previous Year",
                        "Previous Year",
                        "Current Year",
                        "Current Year",
                        "Current Year"
                    ]
                })

                comparison_fig = px.bar(
                    comparison_data,
                    x="Financial Metric",
                    y="Amount",
                    color="Financial Year",
                    barmode="group",
                    text_auto=",.0f",
                    title="Previous Year vs Current Year",
                    labels={
                        "Amount": "Amount (₹)",
                        "Financial Metric": "Financial Metric"
                    },
                    template="plotly_white"
                )

                comparison_fig.update_layout(
                    xaxis_title="",
                    yaxis_title="Amount (₹)",
                    legend_title="Financial Year",
                    hovermode="x unified"
                )

                st.plotly_chart(
                    comparison_fig,
                    use_container_width=True
                )

                # FINANCIAL COMPARISON TABLE

                st.subheader("Financial Comparison Summary")

                comparison_table = pd.DataFrame({
                    "Financial Metric": [
                        "Revenue",
                        "Expenses",
                        "Net Profit",
                        "Profit Margin"
                    ],
                    "Previous Year": [
                        f"₹{previous_revenue:,.2f}",
                        f"₹{previous_expenses:,.2f}",
                        f"₹{previous_profit:,.2f}",
                        f"{financial_data['Previous Profit Margin']}%"
                    ],
                    "Current Year": [
                        f"₹{revenue:,.2f}",
                        f"₹{expenses:,.2f}",
                        f"₹{profit:,.2f}",
                        f"{margin}%"
                    ]
                })

                st.dataframe(
                    comparison_table,
                    use_container_width=True,
                    hide_index=True
                )
                # DOWNLOAD FINANCIAL REPORT

                st.divider()
                st.subheader("Download Financial Report")

                report_data = pd.DataFrame({
                    "Metric": [
                        "Revenue",
                        "Expenses",
                        "Net Profit",
                        "Profit Margin"
                    ],
                    "FY 2024-25": [
                        previous_revenue,
                        previous_expenses,
                        previous_profit,
                        financial_data["Previous Profit Margin"]
                    ],
                    "FY 2025-26": [
                        revenue,
                        expenses,
                        profit,
                        margin
                    ]
                })

                # CSV DOWNLOAD

                csv = report_data.to_csv(index=False)

                st.download_button(
                    label="📥 Download Financial Report (CSV)",
                    data=csv,
                    file_name="Financial_Analysis_Report.csv",
                    mime="text/csv"
                )

                # PDF DOWNLOAD

                pdf_file = generate_pdf_report(financial_data)

                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_file,
                    file_name="Financial_Analysis_Report.pdf",
                    mime="application/pdf"
                )

            else:
                st.info(
                    "Previous year financial data is not available."
                )

        else:
            st.warning("Revenue is zero. Please check your financial data.")
                # BUSINESS INSIGHTS
    elif page == "Business Insights":

        st.subheader("📊 Automated Business Insights")
        st.write(
            "Analyze financial performance and discover "
            "important business trends."
        )

        # FINANCIAL HEALTH STATUS

        st.divider()
        st.subheader("Financial Health Status")

        if margin >= 30:
            st.success("Excellent Financial Performance!")

        elif margin >= 15:
            st.info("Good Financial Performance.")

        elif margin > 0:
            st.warning("Financial Performance Needs Improvement.")

        else:
            st.error("Financial Performance is Poor.")

        # CURRENT FINANCIAL PERFORMANCE

        st.divider()
        st.subheader("Current Financial Performance")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Revenue", f"₹{revenue:,.2f}")
        col2.metric("Total Expenses", f"₹{expenses:,.2f}")
        col3.metric("Net Profit", f"₹{profit:,.2f}")

        col4, col5 = st.columns(2)

        col4.metric("Profit Margin", f"{margin}%")

        expense_ratio = (
            financial_data.get("Expense Ratio")
            if financial_data.get("Expense Ratio") is not None
            else (expenses / revenue * 100 if revenue > 0 else 0)
        )

        col5.metric("Expense Ratio", f"{expense_ratio:.2f}%")

        # PROFITABILITY ANALYSIS

        st.divider()
        st.subheader("Profitability Analysis")

        if profit > 0:

            st.success(
                f"The company generated a net profit of "
                f"₹{profit:,.2f}."
            )

        elif profit < 0:

            st.error(
                f"The company reported a loss of "
                f"₹{abs(profit):,.2f}."
            )

        else:

            st.info("The company is at break-even.")

        # EXPENSE ANALYSIS

        st.subheader("Expense Analysis")

        if expense_ratio > 70:

            st.warning(
                "Expenses are relatively high compared to revenue. "
                "Review operating costs to improve profitability."
            )

        else:

            st.success(
                "Expenses are below 70% of revenue. "
                "Continue monitoring operating costs."
            )

        # BUSINESS RECOMMENDATIONS

        st.divider()
        st.subheader("Business Recommendations")

        if profit < 0:

            st.error(
                "Recommendation: Review operating expenses "
                "and identify ways to increase revenue."
            )

        elif margin < 15:

            st.warning(
                "Recommendation: Improve profit margins "
                "through better cost management."
            )

        else:

            st.success(
                "Recommendation: Maintain profitability "
                "and focus on sustainable business growth."
            )

        if expense_ratio > 70:

            st.warning(
                "Focus on reducing unnecessary expenses."
            )

        # YEAR OVER YEAR ANALYSIS

        previous_revenue = financial_data.get(
            "Previous Revenue", 0
        )

        if previous_revenue > 0:

            st.divider()
            st.subheader("Year-over-Year Business Insights")

            revenue_growth = financial_data.get(
                "Revenue Growth", 0
            )

            expense_growth = financial_data.get(
                "Expense Growth", 0
            )

            profit_growth = financial_data.get(
                "Profit Growth", 0
            )

            margin_improvement = financial_data.get(
                "Margin Improvement", 0
            )

            expense_ratio_improvement = financial_data.get(
                "Expense Ratio Improvement", 0
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Revenue Growth",
                f"{revenue_growth}%"
            )

            col2.metric(
                "Expense Growth",
                f"{expense_growth}%"
            )

            col3.metric(
                "Profit Growth",
                f"{profit_growth}%"
            )

            # REVENUE VS EXPENSE GROWTH

            if revenue_growth > expense_growth:

                st.success(
                    "Revenue is growing faster than expenses. "
                    "This indicates improved financial efficiency."
                )

            elif revenue_growth < expense_growth:

                st.warning(
                    "Expenses are growing faster than revenue. "
                    "Cost control is recommended."
                )

            else:

                st.info(
                    "Revenue and expenses are growing at the same rate."
                )

            # PROFIT GROWTH INSIGHT

            if profit_growth > 0:

                st.success(
                    f"Profit increased by {profit_growth}% "
                    "compared to the previous financial year."
                )

            elif profit_growth < 0:

                st.warning(
                    f"Profit decreased by {abs(profit_growth)}% "
                    "compared to the previous financial year."
                )

            else:

                st.info("Profit remained unchanged.")

            # MARGIN IMPROVEMENT

            if margin_improvement > 0:

                st.success(
                    f"Profit margin improved by "
                    f"{margin_improvement} percentage points."
                )

            elif margin_improvement < 0:

                st.warning(
                    f"Profit margin decreased by "
                    f"{abs(margin_improvement)} percentage points."
                )

            else:

                st.info("Profit margin remained unchanged.")

            # EXPENSE RATIO IMPROVEMENT

            if expense_ratio_improvement > 0:

                st.success(
                    f"Expense ratio improved by "
                    f"{expense_ratio_improvement} percentage points."
                )

            elif expense_ratio_improvement < 0:

                st.warning(
                    "Expense ratio increased. "
                    "Review the company's cost structure."
                )

            else:

                st.info("Expense ratio remained unchanged.")

        else:

            st.info(
                "Previous year data is not available "
                "for Year-over-Year analysis."
            )

    elif page == "Saved Reports":

        st.title("📁 Saved Financial Reports")

        reports = get_all_financial_reports()

        if reports:

            st.success(f"Total Saved Reports: {len(reports)}")

            st.dataframe(
                reports,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("No financial reports found in database.")
    
    elif page == "Saved Reports":

        st.title("📁 Saved Financial Reports")

        reports = get_all_financial_reports()

        if reports:
            st.success(f"Total Saved Reports: {len(reports)}")

            st.dataframe(
                reports,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.warning("No financial reports found in database.")

else:
    st.info(
        "Please upload a financial report PDF or select "
        "'Use Demo Data (Practice)' from the sidebar."
    )
    
