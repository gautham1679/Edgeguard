import os
import time
import random
import pandas as pd
from datetime import datetime

# FIX: Use script location as base
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))
RAW_DIR = os.path.join(PROJECT_ROOT, "data", "raw")

os.makedirs(RAW_DIR, exist_ok=True)

def generate_sensor_data(num_rows=100):
    devices = ["device_1", "device_2", "device_3"]

    data = []
    for _ in range(num_rows):
        device = random.choice(devices)
        temperature = round(random.uniform(20, 80), 2)
        pressure = round(random.uniform(1.0, 3.0), 2)
        vibration = round(random.uniform(0.01, 0.08), 3)

        anomaly = 1 if random.random() < 0.05 else 0

        data.append({
            "timestamp": datetime.utcnow().isoformat(),
            "device_id": device,
            "temperature": temperature,
            "pressure": pressure,
            "vibration": vibration,
            "anomaly": anomaly
        })

    return pd.DataFrame(data)

def main():
    df = generate_sensor_data(num_rows=200)

    filename = f"batch_{int(time.time())}.csv"
    file_path = os.path.join(RAW_DIR, filename)

    df.to_csv(file_path, index=False)
    print(f"[OK] Generated new batch → {file_path}")

if __name__ == "__main__":
    main()
