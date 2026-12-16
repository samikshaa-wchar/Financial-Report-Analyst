import os
import mysql.connector
from dotenv import load_dotenv
from pathlib import Path

# Load .env from main project folder
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ENV_PATH, override=True)


def get_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "127.0.0.1").strip(),
            port=int(os.getenv("DB_PORT", "3307")),
            user=os.getenv("DB_USER", "").strip(),
            password=os.getenv("DB_PASSWORD", "").strip(),
            database=os.getenv("DB_NAME", "").strip()
        )

        return connection

    except mysql.connector.Error as e:
        print("Database Connection Error:", e)
        return None


def save_financial_report(financial_data, company_name="Unknown Company"):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor(buffered=True)

        values = (
            company_name,
            "FY 2024-25",
            "FY 2025-26",
            financial_data["Previous Revenue"],
            financial_data["Revenue"],
            financial_data["Previous Expenses"],
            financial_data["Expenses"],
            financial_data["Previous Profit"],
            financial_data["Profit"]
        )

        check_query = """
        SELECT report_id FROM financial_reports
        WHERE company_name = %s
        AND previous_year = %s
        AND current_year = %s
        AND previous_revenue = %s
        AND current_revenue = %s
        AND previous_expenses = %s
        AND current_expenses = %s
        AND previous_profit = %s
        AND current_profit = %s
        """

        cursor.execute(check_query, values)

        if cursor.fetchone():
            return "duplicate"

        query = """
        INSERT INTO financial_reports (
            company_name,
            previous_year,
            current_year,
            previous_revenue,
            current_revenue,
            previous_expenses,
            current_expenses,
            previous_profit,
            current_profit
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, values)
        connection.commit()

        return True

    except (mysql.connector.Error, KeyError) as e:
        print("Data Saving Error:", e)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        if connection.is_connected():
            connection.close()


def get_all_financial_reports():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True, buffered=True)

        query = """
        SELECT *
        FROM financial_reports
        ORDER BY report_id DESC
        """

        cursor.execute(query)

        return cursor.fetchall()

    except mysql.connector.Error as e:
        print("Fetch Reports Error:", e)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if connection.is_connected():
            connection.close()


if __name__ == "__main__":
    print("Database module is ready!")