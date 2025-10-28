import pandas as pd

df = pd.read_csv("compliance_models.csv")

columns = ["AZURE", "AWS"]

df.loc[df["provider"].isin(columns), "allow_merge"] = True

df.to_csv("updated_file.csv", index = False)

print("File updates")