import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

sample = pd.read_csv(BASE_DIR / "dataset" / "sample_claims.csv")

print(sample.columns.tolist())
print()
print(sample.head())
