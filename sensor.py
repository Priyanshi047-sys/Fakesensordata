import time
import random
import requests

devices = {
    "sensor_1": "key123",
    "sensor_2": "key456"
}

while True:
    for device, key in devices.items():
        data = {
            "device_id": device,
            "api_key": key,
            "soil_moisture": random.randint(30, 80),
            "timestamp": time.time()
        }

        try:
            res = requests.post("http://127.0.0.1:5000/data", json=data)
            print("Sent:", data, "Response:", res.json())
        except:
            print("Server not running")

    time.sleep(5)