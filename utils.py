import json

DATA_FILE = "data/requests.json"

def load_requests():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_requests(requests):
    with open(DATA_FILE, "w") as f:
        json.dump(requests, f, indent=4)

def calculate_priority(request):
    # priority = (urgency * impact) / effort
    return round((request["urgency"] * request["impact"]) / max(1, request["effort"]), 2)

def get_alerts(requests):
    alerts = []
    for r in requests:
        if r["urgency"] >= 4 and r["status"] != "done":
            alerts.append(f"High priority: {r['title']}")
    return alerts