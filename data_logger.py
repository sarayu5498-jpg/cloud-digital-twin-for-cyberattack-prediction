import csv
import os

def log_data(twin, attack_type):

    file_exists = os.path.isfile("training_data.csv")

    with open("training_data.csv","a",newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "avg_cpu",
                "max_cpu",
                "avg_memory",
                "max_memory",
                "avg_network",
                "attack_type"
            ])

        writer.writerow([
            twin["avg_cpu"],
            twin["max_cpu"],
            twin["avg_memory"],
            twin["max_memory"],
            twin["avg_network"],
            attack_type
        ])