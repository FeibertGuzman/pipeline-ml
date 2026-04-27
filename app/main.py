from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np
import os

app = FastAPI(title="California Housing Prediction API")

# Path to artifacts
MODEL_PATH = "data/modelo.pkl"
SCALER_PATH = "data/scaler.pkl"
METRICS_PATH = "data/metricas.txt"

class HouseFeatures(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float

@app.get("/health")
def health_check():
    return {"status": "ok", "model_loaded": os.path.exists(MODEL_PATH)}

@app.get("/api/metrics")
def get_metrics():
    if not os.path.exists(METRICS_PATH):
        return {"error": "Metrics not found. Please run the Airflow pipeline first."}
    
    with open(METRICS_PATH, "r") as f:
        lines = f.readlines()
    
    metrics = {}
    for line in lines:
        if ":" in line:
            key, val = line.split(":", 1)
            metrics[key.strip()] = val.strip()
    return metrics

@app.post("/api/predict")
def predict(features: HouseFeatures):
    if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH):
        raise HTTPException(status_code=404, detail="Model or Scaler not found. Run the pipeline first.")
    
    try:
        # Load model and scaler
        model = joblib.load(MODEL_PATH)
        scaler = joblib.load(SCALER_PATH)
        
        # Prepare input
        input_data = pd.DataFrame([features.dict()])
        
        # Scale features
        # Note: In the pipeline, only some columns were scaled, but the training logic used X.drop('precio')
        # Let's check which columns were scaled in ml_pipeline.py
        # Actually, in ml_pipeline.py: df[columnas_numericas] = scaler.fit_transform(df[columnas_numericas])
        # But wait, in the training step: X = df.drop('precio', axis=1) -> model.fit(X_train, y_train)
        # This means the model was trained on the scaled dataframe.
        
        # In my ml_pipeline.py, I did:
        # scaler = StandardScaler()
        # columnas_numericas = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms', 'Population', 'AveOccup']
        # df[columnas_numericas] = scaler.fit_transform(df[columnas_numericas])
        # Then X = df.drop('precio', axis=1) -> X includes (scaled features + Latitude/Longitude)
        
        # So I must scale only the same columns
        cols_to_scale = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms', 'Population', 'AveOccup']
        input_data[cols_to_scale] = scaler.transform(input_data[cols_to_scale])
        
        # Prediction
        prediction = model.predict(input_data)
        
        return {
            "prediction": float(prediction[0]),
            "unit": "$100,000s",
            "formatted_price": f"${prediction[0]*100000:,.2f}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Serve static files
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
