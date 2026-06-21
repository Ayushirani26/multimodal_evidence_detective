import pandas as pd

claims = pd.read_csv("dataset/claims.csv")

total_images = 0

for paths in claims["image_paths"]:

    if pd.isna(paths):
        continue

    total_images += len(str(paths).split(";"))

print("Claims:", len(claims))
print("Images:", total_images)