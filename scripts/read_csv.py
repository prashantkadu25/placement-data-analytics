import pandas as pd
from pathlib import Path

data_folder = Path("data")

files = [
    "Skill Test - Database - Enrolments.csv",
    "Skill Test - Database - Candidates.csv",
    "Skill Test - Database - Applications.csv",
    "Skill Test - Database - Interviews.csv",
    "Skill Test - Database - Job Openings.csv"
]

for file in files:
    print("=" * 80)
    print(f"File: {file}")

    df = pd.read_csv(data_folder / file)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nFirst 3 Rows:")
    print(df.head(3))

    print("\n")