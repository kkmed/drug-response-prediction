import os
import pandas as pd

# Resolve paths relative to the project root
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(base_dir, "data", "GDSC_DATASET.csv")

df = pd.read_csv(path)
data = df.copy()
data.head()

data = data.dropna()

q33 = data["LN_IC50"].quantile(0.33)
q67 = data["LN_IC50"].quantile(0.67)

def classify(ic50):
  if ic50 < q33:
    return "Sensitive"
  elif ic50 < q67:
    return "Intermediate"
  else:
    return "Resistant"

data["Response"] = data["LN_IC50"].apply(classify)

data = data.drop(
    ["COSMIC_ID","DRUG_ID","LN_IC50","AUC","Z_SCORE",
     "CELL_LINE_NAME","DRUG_NAME","TCGA_DESC",
     "GDSC Tissue descriptor 2"],
    axis=1,
    errors="ignore"
)

categorical_cols = data.drop("Response", axis=1)\
                       .select_dtypes(include=["object"])\
                       .columns


data = pd.get_dummies(
    data,
    columns=categorical_cols,
    dtype=int
)

data.columns = data.columns.str.lower()

output_path = os.path.join(base_dir, "data", "gdsc_cleanup.csv")
data.to_csv(output_path, index=False)
print("Data cleanup complete. Processed dataset saved to:", output_path)
