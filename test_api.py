import requests
import json

data = {
    "company": "ADP",
    "role": "SDE Intern",
    "experience_level": "Fresher"
}

print("Testing /analyze endpoint...")
response = requests.post("http://localhost:8000/analyze", json=data)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    res_json = response.json()
    print("Success! Keys in response:")
    print(list(res_json.keys()))
    print(f"Readiness Score: {res_json['preparation_roadmap']['readiness_score']}")
else:
    print(response.text)
