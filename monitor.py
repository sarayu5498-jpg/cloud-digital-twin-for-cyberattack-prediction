import psutil
import time
import csv
from datetime import datetime

def collect_metrics(window=10):
    data = []

    for _ in range(window):
        cpu = psutil.cpu_percent()
        memory = psutil.virtual_memory().percent
        net = psutil.net_io_counters().bytes_sent + psutil.net_io_counters().bytes_recv

        data.append((cpu, memory, net))
        time.sleep(1)

    return data