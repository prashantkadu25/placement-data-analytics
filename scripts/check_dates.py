import pandas as pd
from pathlib import Path

data_folder = Path("data")

files = data_folder.glob("*.csv")

for file in files:
    df = pd.read_csv(file)

    print("=" * 80)
    print(file.name)

    for col in df.columns:
        if "date" in col.lower() or "time" in col.lower() or col in ["From", "To"]:
            print(f"\nColumn: {col}")
            print(df[col].dropna().head(5).tolist())