import os
import joblib
import pandas as pd

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(base_dir, "models", "logistic_regression_model.pkl")
feature_cols_path = os.path.join(base_dir, "models", "feature_columns.pkl")

lr = joblib.load(model_path)
cols = joblib.load(feature_cols_path)

def predict_from_csv(csv_file):
    data = pd.read_csv(csv_file)
    categorical_cols = data.select_dtypes(include=["object"]).columns
    data = pd.get_dummies(data,columns=categorical_cols,dtype=int)
    data.columns = data.columns.str.lower()
    data = data.reindex(columns=cols,fill_value=0)
    print("Non-zero columns:", (data != 0).any().sum(), "out of", len(data.columns))
    predictions = lr.predict(data)
    probabilities = lr.predict_proba(data)
    results = pd.DataFrame({
        "Predicted Class" : predictions,
        "Sensitive %" : (probabilities[:,2]*100).round(1),
        "Intermediate %" : (probabilities[:,0]*100).round(1),
        "Resistant %": (probabilities[:,1]*100).round(1)
    })
    return results
