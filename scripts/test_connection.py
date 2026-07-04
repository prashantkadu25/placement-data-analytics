import pyodbc

server = r"PRASHANT\SQLEXPRESS"
database = "PlacementAnalyticsDB"

try:
    conn = pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
    )

    print("✅ Connected to SQL Server successfully!")

    cursor = conn.cursor()
    cursor.execute("SELECT @@VERSION")

    row = cursor.fetchone()

    print("\nSQL Server Version:\n")
    print(row[0])

    conn.close()

except Exception as e:
    print("❌ Connection Failed")
    print(e)