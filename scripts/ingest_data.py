import json
import requests
import time

API_URL = "http://localhost:8000/ingest"
DATA_PATH = "../data/disaster_events.json"

def main():
    print(f"Reading data from {DATA_PATH}...")
    with open(DATA_PATH, "r") as f:
        events = json.load(f)

    # Transform to new schema
    transformed_events = []
    print(f"Transforming {len(events)} events...")
    
    for e in events:
        new_event = {
            "event_id": e["event_id"],
            "event_type": e["event_type"],
            "region": e["region"],
            "severity": e["severity"],
            "timestamp": e["timestamp"],
            "location": {
                "lat": e["lat"],
                "lon": e["lon"]
            },
            "source": e.get("source", "news"),
            "original_text": e["description"],
            "description": e["description"], # Backup
            "status": "active",
            "confidence": 0.5,
            "access_count": 0,
            "tenant_id": "global"
        }
        transformed_events.append(new_event)

    # Send valid batches
    batch_size = 50
    for i in range(0, len(transformed_events), batch_size):
        batch = transformed_events[i : i + batch_size]
        print(f"Sending batch {i // batch_size + 1} ({len(batch)} events)...")
        
        try:
            resp = requests.post(API_URL, json=batch)
            if resp.status_code == 200:
                print(f"Success! Processed IDs: {resp.json()[:3]}...")
            else:
                print(f"Error ({resp.status_code}): {resp.text}")
        except Exception as ex:
             print(f"Connection failed: {ex}")
             break
        
        # Rate limit friendly
        time.sleep(0.1)

if __name__ == "__main__":
    main()
