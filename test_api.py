import requests
import os
import json

BASE_URL = 'http://localhost:8001'

print("--- Testing API on Port 8001 ---")

# 1. /health
print("\n1. GET /health")
try:
    res = requests.get(f"{BASE_URL}/health")
    print(json.dumps(res.json(), indent=2))
except Exception as e:
    print("Error:", e)

img_path = "test.jpg"
if os.path.exists(img_path):
    # 2. /ocr
    print("\n2. POST /ocr")
    with open(img_path, "rb") as f:
        res = requests.post(f"{BASE_URL}/ocr", files={"file": f})
        print(json.dumps(res.json(), indent=2))
        
    # 3. /detect
    print("\n3. POST /detect")
    with open(img_path, "rb") as f:
        res = requests.post(f"{BASE_URL}/detect", files={"file": f})
        print(json.dumps(res.json(), indent=2))
else:
    print(f"\n[!] {img_path} not found. Skipping /ocr and /detect tests.")

# 4. /document-flags
print("\n4. POST /document-flags")
# Simulating a detected overlapping credit card + laptop
payload = {
    "ocr_results": [{"text": "1234-5678-9876-5432", "bbox": [50, 50, 200, 30], "confidence": 0.99}],
    "yolo_results": [{"class": "laptop", "bbox": [0, 0, 400, 200], "confidence": 0.85}]
}
res = requests.post(f"{BASE_URL}/document-flags", json=payload)
print(json.dumps(res.json(), indent=2))

# 5. /explain
print("\n5. POST /explain")
payload = {"flag_type": "gps_metadata", "context": {"lat": 12.34, "lon": 56.78}}
res = requests.post(f"{BASE_URL}/explain", json=payload)
print(json.dumps(res.json(), indent=2))
