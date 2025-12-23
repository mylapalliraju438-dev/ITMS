import requests
import random

url = "http://127.0.0.1:5000/analyze"

data = {
    "vehicle_no": "TS09AB1234",
    "speed": random.randint(40, 120),
    "signal_jump": random.choice([0, 1])
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Raw Response:", response.text)
