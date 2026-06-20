import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib

# Resolve paths relative to the project root
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(base_dir, "data", "gdsc_cleanup.csv")
df = pd.read_csv(path)
data = df.copy()
data.head()

x = data.drop('response',axis=1)
y = data['response']

x_train,x_test,y_train,y_test = train_test_split(
    x,
    y,
    test_size = 0.3,
    random_state = 42,
    stratify = y
)

lr = LogisticRegression(C = 1,penalty = 'l2', solver = 'saga', n_jobs = -1)
lr.fit(x_train,y_train)

model_path = os.path.join(base_dir, "models", "logistic_regression_model.pkl")
feature_cols_path = os.path.join(base_dir, "models", "feature_columns.pkl")

joblib.dump(lr, model_path)
joblib.dump(list(x_train.columns), feature_cols_path)
print("Model training complete. Model saved to:", model_path)
print("Feature columns metadata saved to:", feature_cols_path)
