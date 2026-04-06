import random

attack_counter = 0

def simulate_attack(twin):
    global attack_counter

    attack_type = attack_counter % 6
    attack_counter += 1

    if attack_type == 0:  # NORMAL
        twin["avg_cpu"] = random.uniform(20, 40)
        twin["max_cpu"] = random.uniform(40, 60)
        twin["avg_memory"] = random.uniform(30, 50)
        twin["max_memory"] = random.uniform(50, 70)
        twin["avg_network"] = random.uniform(50, 150)

    elif attack_type == 1:  # DDoS
        twin["avg_cpu"] = random.uniform(40, 60)
        twin["max_cpu"] = random.uniform(60, 80)
        twin["avg_memory"] = random.uniform(40, 60)
        twin["max_memory"] = random.uniform(60, 80)
        twin["avg_network"] = random.uniform(500, 900)  # VERY HIGH

    elif attack_type == 2:  # Resource Exhaustion
        twin["avg_cpu"] = random.uniform(80, 95)  # VERY HIGH CPU
        twin["max_cpu"] = random.uniform(95, 100)
        twin["avg_memory"] = random.uniform(80, 95)  # VERY HIGH MEMORY
        twin["max_memory"] = random.uniform(95, 100)
        twin["avg_network"] = random.uniform(100, 200)

    elif attack_type == 3:  # Brute Force
        twin["avg_cpu"] = random.uniform(60, 80)
        twin["max_cpu"] = random.uniform(85, 100)  # spikes
        twin["avg_memory"] = random.uniform(40, 60)
        twin["max_memory"] = random.uniform(60, 75)
        twin["avg_network"] = random.uniform(200, 350)

    elif attack_type == 4:  # Data Exfiltration
        twin["avg_cpu"] = random.uniform(30, 50)
        twin["max_cpu"] = random.uniform(50, 70)
        twin["avg_memory"] = random.uniform(40, 60)
        twin["max_memory"] = random.uniform(60, 75)
        twin["avg_network"] = random.uniform(700, 1000)  # EXTREME NETWORK

    elif attack_type == 5:  # Insider Threat
        twin["avg_cpu"] = random.uniform(45, 60)
        twin["max_cpu"] = random.uniform(60, 75)
        twin["avg_memory"] = random.uniform(55, 70)
        twin["max_memory"] = random.uniform(70, 85)
        twin["avg_network"] = random.uniform(150, 250)

    return twin, attack_type