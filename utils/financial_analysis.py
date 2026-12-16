import re


def extract_financial_values(text):

    financial_data = {}

    def extract_two_year_values(label):

        pattern = (
            rf"{label}\s*"
            rf"(?:₹|Rs\.?|INR)?\s*([\d,]+\.?\d*)\s*"
            rf"(?:₹|Rs\.?|INR)?\s*([\d,]+\.?\d*)"
        )

        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return (
                float(match.group(1).replace(",", "")),
                float(match.group(2).replace(",", ""))
            )

        return None, None

    # Extract financial values
    old_revenue, new_revenue = extract_two_year_values("Total Revenue")
    old_expenses, new_expenses = extract_two_year_values("Total Expenses")
    old_profit, new_profit = extract_two_year_values("Net Profit")

    # Validate extracted values
    values = [
        old_revenue, new_revenue,
        old_expenses, new_expenses,
        old_profit, new_profit
    ]

    if any(value is None for value in values):

        raise ValueError(
            "Unable to extract all financial values. "
            "Please check the uploaded PDF format."
        )

    if old_revenue <= 0 or new_revenue <= 0:
        raise ValueError("Revenue must be greater than zero.")

    if old_expenses < 0 or new_expenses < 0:
        raise ValueError("Expenses cannot be negative.")

    # Current year financial data
    financial_data["Revenue"] = new_revenue
    financial_data["Expenses"] = new_expenses
    financial_data["Profit"] = new_profit

    # Previous year financial data
    financial_data["Previous Revenue"] = old_revenue
    financial_data["Previous Expenses"] = old_expenses
    financial_data["Previous Profit"] = old_profit

    # Profit Margin
    old_margin = (old_profit / old_revenue) * 100
    new_margin = (new_profit / new_revenue) * 100

    financial_data["Previous Profit Margin"] = round(old_margin, 2)
    financial_data["Profit Margin"] = round(new_margin, 2)

    # Expense Ratio
    old_expense_ratio = (old_expenses / old_revenue) * 100
    new_expense_ratio = (new_expenses / new_revenue) * 100

    financial_data["Previous Expense Ratio"] = round(
        old_expense_ratio, 2
    )

    financial_data["Expense Ratio"] = round(
        new_expense_ratio, 2
    )

    # Net Profit Ratio
    financial_data["Net Profit Ratio"] = round(
        (new_profit / new_revenue) * 100, 2
    )

    # Savings / Operating Difference
    financial_data["Savings"] = round(
        new_revenue - new_expenses, 2
    )

    # Growth Calculation
    def calculate_growth(old, new):

        if old == 0:
            return 0.0

        return round(((new - old) / abs(old)) * 100, 2)

    financial_data["Revenue Growth"] = calculate_growth(
        old_revenue, new_revenue
    )

    financial_data["Expense Growth"] = calculate_growth(
        old_expenses, new_expenses
    )

    financial_data["Profit Growth"] = calculate_growth(
        old_profit, new_profit
    )

    # Profit Margin Improvement
    financial_data["Margin Improvement"] = round(
        new_margin - old_margin, 2
    )

    # Expense Ratio Improvement
    financial_data["Expense Ratio Improvement"] = round(
        old_expense_ratio - new_expense_ratio, 2
    )

    return financial_data