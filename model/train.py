import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("../historical_sensor_data.csv")

X = df.drop("failure", axis=1)
y = df["failure"]

model = RandomForestClassifier()

model.fit(X, y)

joblib.dump(model, "failure_prediction.pkl")

print("Model Trained Successfully")