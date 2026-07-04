import pyodbc

SERVER = r"PRASHANT\SQLEXPRESS"
DATABASE = "PlacementAnalyticsDB"


def get_connection():

    conn = pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
    )

    return conn