from pathlib import Path
import pandas as pd

from db import get_connection
from transformer import (
    clean_columns,
    clean_data,
    rename_columns,
    convert_dates
)
from loader import bulk_insert, truncate_table

DATA_FOLDER = Path("data")

CSV_FILES = {
    "Enrolments": "Skill Test - Database - Enrolments.csv",
    "Candidates": "Skill Test - Database - Candidates.csv",
    "Applications": "Skill Test - Database - Applications.csv",
    "Interviews": "Skill Test - Database - Interviews.csv",
    "JobOpenings": "Skill Test - Database - Job Openings.csv"
}


def process_dataframe(filename):
    df = pd.read_csv(DATA_FOLDER / filename)

    df = clean_columns(df)
    df = rename_columns(df)
    df = clean_data(df)
    df = convert_dates(df)

    return df


def main():

    print("=" * 70)
    print("PLACEMENT ANALYTICS ETL PIPELINE")
    print("=" * 70)

    conn = get_connection()
    cursor = conn.cursor()

    try:

        load_order = [
            "Candidates",
            "JobOpenings",
            "Enrolments",
            "Applications",
            "Interviews"
        ]

        for table in load_order:

            print(f"\nProcessing {table}...")

            df = process_dataframe(CSV_FILES[table])

            print(df.astype(str).apply(lambda col: col.str.len().max()))

            truncate_table(cursor, table)

            try:
                bulk_insert(cursor, table, df)
            except Exception as e:
                print(f"\n❌ Error while loading table: {table}")
                print(df.dtypes)
                raise

        conn.commit()

        print("\n✅ All tables loaded successfully.")

    except Exception as e:

        conn.rollback()

        print("\n❌ ETL Failed")
        print(e)

    finally:

        cursor.close()
        conn.close()


if __name__ == "__main__":
    main()