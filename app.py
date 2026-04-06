from flask import Flask, jsonify, render_template
from flask_cors import CORS

from prediction import predict_attack
from monitor import collect_metrics
from digital_twin import create_digital_twin
from attack_simulation import simulate_attack

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict")
def predict():

    metrics = collect_metrics()
    twin = create_digital_twin(metrics)
    twin, attack_type = simulate_attack(twin)

    attack, confidence = predict_attack(twin)

    return jsonify({
        "attack": attack,
        "confidence": round(confidence * 100, 2),
        "cpu": twin["avg_cpu"],
        "memory": twin["avg_memory"],
        "network": twin["avg_network"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)