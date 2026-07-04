import pandas as pd
from pathlib import Path

data_folder = Path("data")

for file in data_folder.glob("*.csv"):
    print("=" * 80)
    print(f"📁 File: {file.name}")

    df = pd.read_csv(file)

    print(f"\nShape: {df.shape}")

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())
    print()