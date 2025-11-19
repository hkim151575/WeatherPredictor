# app/api.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from pathlib import Path
from src.utils.config import DATA_PROCESSED

app = FastAPI(title="Rain in +10 days Predictor")

MODEL_PATH = Path(DATA_PROCESSED.parent) / "models" / "rf_rain_predictor.joblib"
model = None
if MODEL_PATH.exists():
    model = joblib.load(MODEL_PATH)

class InputFeatures(BaseModel):
    temperature_2m: float
    relativehumidity_2m: float
    windspeed_10m: float
    precipitation: float
    temp_roll_3h: float
    temp_roll_24h: float
    humidity_roll_6h: float
    precip_cumsum_24h: float

@app.post("/predict")
def predict(payload: InputFeatures):
    if model is None:
        return {"error": "Model not found. Train model first."}
    x = pd.DataFrame([payload.dict()])
    pred = model.predict(x)[0]
    prob = model.predict_proba(x).max()
    return {"rain_in_10_days": int(pred), "probability": float(prob)}
