import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

requirements = pd.read_csv(
    BASE_DIR / "dataset" / "evidence_requirements.csv"
)

def get_requirement(claim_object):

    rows = requirements[
        (requirements["claim_object"] == claim_object)
        | (requirements["claim_object"] == "all")
    ]

    return "; ".join(
        rows["minimum_image_evidence"].tolist()
    )