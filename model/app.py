from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("failure_prediction.pkl")

@app.get("/")
def home():
    return {"message": "Predictive Maintenance API Running"}

@app.post("/predict")
def predict(data: dict):

    features = np.array([[
        data["temperature"],
        data["vibration"],
        data["pressure"],
        data["rpm"],
        data["current"]
    ]])

    probability = model.predict_proba(features)[0][1]

    return {
        "failure_probability": float(probability)
    }