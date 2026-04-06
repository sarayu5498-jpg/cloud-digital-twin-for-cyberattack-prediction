import json

def create_digital_twin(metrics):
    cpu_vals = [m[0] for m in metrics]
    mem_vals = [m[1] for m in metrics]
    net_vals = [m[2] for m in metrics]

    twin = {
        "avg_cpu": sum(cpu_vals) / len(cpu_vals),
        "max_cpu": max(cpu_vals),
        "avg_memory": sum(mem_vals) / len(mem_vals),
        "max_memory": max(mem_vals),
        "avg_network": sum(net_vals) / len(net_vals)
    }

    with open("twin_state.json", "w") as f:
        json.dump(twin, f, indent=4)

    return twin