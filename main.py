import time

from monitor import collect_metrics
from digital_twin import create_digital_twin
from attack_simulation import simulate_attack
from data_logger import log_data
from prediction import predict_attack

print("System started...")

while True:

    metrics = collect_metrics()

    twin = create_digital_twin(metrics)

    twin, attack_type = simulate_attack(twin)

    log_data(twin, attack_type)

    attack, confidence = predict_attack(twin)

    print("Predicted Attack:", attack)
    print("Confidence:", round(confidence*100,2), "%")
    print("--------------------------------")
    
    time.sleep(5)