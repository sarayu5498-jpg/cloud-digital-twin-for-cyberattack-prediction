import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Train anomaly model
def train_anomaly_model():

    data = pd.read_csv("training_data.csv")

    X = data.drop("attack_type", axis=1)

    model = IsolationForest(contamination=0.2, random_state=42)

    model.fit(X)

    joblib.dump(model, "anomaly_model.pkl")

    print("Anomaly model trained")


# Detect anomaly
def detect_anomaly(twin):

    model = joblib.load("anomaly_model.pkl")

    sample = pd.DataFrame([{
        "avg_cpu": twin["avg_cpu"],
        "max_cpu": twin["max_cpu"],
        "avg_memory": twin["avg_memory"],
        "max_memory": twin["max_memory"],
        "avg_network": twin["avg_network"]
    }])

    result = model.predict(sample)[0]

    if result == -1:
        return "ANOMALY DETECTED"
    else:
        return "NORMAL"
    
if __name__ == "__main__":
    train_anomaly_model()