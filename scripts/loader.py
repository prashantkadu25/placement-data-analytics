import pyodbc
import pandas as pd

def truncate_table(cursor, table_name):
    """
    Deletes old data before loading new data.
    """

    cursor.execute(f"DELETE FROM dbo.{table_name}")


def bulk_insert(cursor, table_name, dataframe):
    """
    Fast bulk insert using executemany().
    """

    dataframe = dataframe.astype(object).where(pd.notnull(dataframe), None)

    columns = list(dataframe.columns)

    placeholders = ",".join(["?"] * len(columns))

    sql = f"""
    INSERT INTO dbo.{table_name}
    ({",".join(columns)})
    VALUES ({placeholders})
    """

    values = []

    for row in dataframe.itertuples(index=False, name=None):

        clean_row = []

        for value in row:

            if pd.isna(value):
                clean_row.append(None)

            elif hasattr(value, "item"):
                clean_row.append(value.item())

            elif isinstance(value, pd.Timestamp):
                clean_row.append(value.to_pydatetime())

            else:
                clean_row.append(value)

        values.append(tuple(clean_row))

    #cursor.fast_executemany = True
    cursor.executemany(sql, values)

    print(f"✅ {table_name}: {len(values)} rows inserted")