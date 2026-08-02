# preprocess.py
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# ---------------- Handle Missing Values ----------------
def handle_missing(data):
    """
    Replace missing values with safe defaults or averages.
    """
    defaults = {"bp": 120, "hr": 80, "glucose": 100, "cholesterol": 180}
    for key in defaults:
        if key not in data or data[key] is None:
            data[key] = defaults[key]
    return data

# ---------------- Normalize Data ----------------
def normalize(data):
    """
    Scale values into [0,1] range using MinMaxScaler.
    """
    arr = np.array([[data["bp"], data["hr"], data["glucose"], data["cholesterol"]]])
    scaler = MinMaxScaler(feature_range=(0,1))
    arr_scaled = scaler.fit_transform(arr)
    return arr_scaled[0]

# ---------------- Fuzzy Logic (Optional) ----------------
def fuzzy_risk(data):
    """
    Simple fuzzy rule-based risk scoring.
    """
    risk = 0
    if data["bp"] > 140: risk += 0.2
    if data["hr"] > 100: risk += 0.2
    if data["glucose"] > 150: risk += 0.3
    if data["cholesterol"] > 220: risk += 0.3
    return min(risk, 1.0)

# ---------------- Main Preprocess Function ----------------
def preprocess(data):
    """
    Full preprocessing pipeline:
    1. Handle missing values
    2. Normalize data
    3. Compute fuzzy risk score
    """
    clean = handle_missing(data)
    normalized = normalize(clean)
    risk_score = fuzzy_risk(clean)
    return {"normalized": normalized, "fuzzy_risk": risk_score}

if __name__ == "__main__":
    sample = {"bp": 145, "hr": 110, "glucose": 160, "cholesterol": 230}
    result = preprocess(sample)
    print("Raw:", sample)
    print("Processed:", result)
