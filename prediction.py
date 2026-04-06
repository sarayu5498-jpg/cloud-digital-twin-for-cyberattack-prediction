import joblib
import pandas as pd

model = joblib.load("risk_model.pkl")

labels = {
    0: "NORMAL",
    1: "DDoS ATTACK",
    2: "RESOURCE EXHAUSTION",
    3: "BRUTE FORCE",
    4: "DATA EXFILTRATION",
    5: "INSIDER THREAT"
}

def predict_attack(twin):

    features = pd.DataFrame([{
        "avg_cpu":twin["avg_cpu"],
        "max_cpu":twin["max_cpu"],
        "avg_memory":twin["avg_memory"],
        "max_memory":twin["max_memory"],
        "avg_network":twin["avg_network"]
    }])

    prediction = model.predict(features)[0]
    probability = max(model.predict_proba(features)[0])

    return labels[prediction], probability 