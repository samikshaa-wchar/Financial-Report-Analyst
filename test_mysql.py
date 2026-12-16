from utils.database import get_connection

connection = get_connection()

if connection and connection.is_connected():
    print("MySQL 8.0 Connected Successfully!")
    connection.close()
else:
    print("MySQL Connection Failed!")
