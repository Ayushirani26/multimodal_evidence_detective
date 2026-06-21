import pandas as pd

a = pd.read_csv("output_part1.csv")
b = pd.read_csv("output_part2.csv")

final = pd.concat([a, b], ignore_index=True)

final.to_csv("output.csv", index=False)

print("Rows:", len(final))