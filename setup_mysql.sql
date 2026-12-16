CREATE DATABASE IF NOT EXISTS financial_report_db;

CREATE USER IF NOT EXISTS 'financial_app'@'localhost'
IDENTIFIED BY 'CHANGE_THIS_PASSWORD';

GRANT ALL PRIVILEGES ON financial_report_db.*
TO 'financial_app'@'localhost';

FLUSH PRIVILEGES;


