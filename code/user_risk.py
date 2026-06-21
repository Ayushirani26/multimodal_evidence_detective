import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

history = pd.read_csv(BASE_DIR / "dataset" / "user_history.csv")


def get_user_risk(user_id):
    row = history[history["user_id"] == user_id]

    if row.empty:
        return "none"

    return row.iloc[0]["history_flags"]