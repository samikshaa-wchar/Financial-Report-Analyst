from utils.database import get_connection

connection = get_connection()

if connection is None:
    print("Database Connection Failed!")
else:
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS financial_reports (
                report_id INT AUTO_INCREMENT PRIMARY KEY,
                company_name VARCHAR(150),
                previous_year VARCHAR(20),
                current_year VARCHAR(20),
                previous_revenue DECIMAL(15,2),
                current_revenue DECIMAL(15,2),
                previous_expenses DECIMAL(15,2),
                current_expenses DECIMAL(15,2),
                previous_profit DECIMAL(15,2),
                current_profit DECIMAL(15,2),
                uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()

        print("Financial Reports Table Created Successfully!")

    except Exception as e:
        print("Database Setup Error:", e)

    finally:
        if cursor:
            cursor.close()
        connection.close()