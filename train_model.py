import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

data = pd.read_csv("training_data.csv")

X = data.drop("attack_type", axis=1)
y = data["attack_type"]

model = LogisticRegression(
    max_iter=1000,
    multi_class="multinomial",
    class_weight="balanced"
)

model.fit(X, y)

joblib.dump(model, "risk_model.pkl")

print("Model trained successfully")