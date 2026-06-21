from pathlib import Path
import pandas as pd

from image_analyzer import analyze_image
from user_risk import get_user_risk

from requirements_helper import get_requirement

BASE_DIR = Path(__file__).resolve().parent.parent

claims = pd.read_csv(BASE_DIR / "dataset" / "claims.csv")

history = pd.read_csv(BASE_DIR / "dataset" / "user_history.csv")

requirements = pd.read_csv(
    BASE_DIR / "dataset" / "evidence_requirements.csv"
)
print("Claims:", len(claims))
print("History rows:", len(history))
print("Requirements rows:", len(requirements))

results = []
output_file = BASE_DIR / "output.csv"
for index, row in claims.iterrows():

    print(f"\nProcessing Claim {index+1}/{len(claims)}")

    if pd.isna(row["image_paths"]):
        print("Skipping row with missing image_paths")
        continue


    image_paths =str(row["image_paths"]).split(";")
    image_results = []
    for img_path in image_paths:

        full_path = BASE_DIR / "dataset" / img_path
        image_id = Path(img_path).stem

        try:
            result = analyze_image(
                full_path,
                row["claim_object"],
                row["user_claim"]
                )
            print("Got result:", result)
            result["supporting_image_ids"] = image_id
            image_results.append(result)
                
            print("Done:", full_path.name)

        except Exception as e:
            print("ERROR:", e)
            continue

    if len(image_results) > 0:
        print("Images analyzed for this claim:", len(image_results))
        best_result = image_results[0]

        for r in image_results:
            if r.get("claim_status", "").lower().startswith("supported"):
                best_result = r
                break

        results.append({
            "user_id": row["user_id"],
            "image_paths": row["image_paths"],
            "user_claim": row["user_claim"],
            "claim_object": row["claim_object"],

            "evidence_standard_met": best_result.get("evidence_standard_met", ""),
            "evidence_standard_met_reason": best_result.get("evidence_standard_met_reason", ""),
            "risk_flags": get_user_risk(row["user_id"]),
            "issue_type": best_result.get("issue_type", ""),
            "object_part": best_result.get("object_part", ""),
            "claim_status": best_result.get("claim_status", ""),
            "claim_status_justification": best_result.get("claim_status_justification", ""),
            "supporting_image_ids": best_result.get("supporting_image_ids", ""),
            "valid_image": best_result.get("valid_image", ""),
            "severity": best_result.get("severity", "")
            })
        pd.DataFrame(results).to_csv(output_file, index=False) 

print("TOTAL OUTPUT ROWS =", len(results))

output_df = pd.DataFrame(results)

output_df.to_csv(output_file, index=False)

print("\nSaved to:", output_file)