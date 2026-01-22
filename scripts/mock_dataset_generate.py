import json
import random
from datetime import datetime, timedelta

# Configuration
regions_data = {
    "flood": [
        {"region": "Assam", "lat": 26.15, "lon": 91.77},
        {"region": "Bihar", "lat": 25.59, "lon": 85.13},
        {"region": "Kerala", "lat": 10.85, "lon": 76.27},
        {"region": "Uttarakhand", "lat": 30.07, "lon": 79.01},
        {"region": "West Bengal", "lat": 22.57, "lon": 88.36},
        {"region": "Mumbai", "lat": 19.07, "lon": 72.87},
        {"region": "Chennai", "lat": 13.08, "lon": 80.27},
    ],
    "cyclone": [
        {"region": "Odisha", "lat": 20.29, "lon": 85.82},
        {"region": "Andhra Pradesh", "lat": 15.91, "lon": 79.74},
        {"region": "Tamil Nadu", "lat": 11.12, "lon": 78.65},
        {"region": "West Bengal", "lat": 22.57, "lon": 88.36},
        {"region": "Gujarat", "lat": 22.30, "lon": 70.80},
        {"region": "Puducherry", "lat": 11.93, "lon": 79.83},
    ],
    "fire": [
        {"region": "Uttarakhand", "lat": 30.07, "lon": 79.01},
        {"region": "Himachal Pradesh", "lat": 31.10, "lon": 77.17},
        {"region": "Karnataka", "lat": 12.97, "lon": 77.59},
        {"region": "Maharashtra", "lat": 19.07, "lon": 72.87},
        {"region": "Madhya Pradesh", "lat": 23.25, "lon": 77.41},
        {"region": "Rajasthan", "lat": 26.91, "lon": 75.78},
        {"region": "Delhi", "lat": 28.70, "lon": 77.10},
    ],
    "earthquake": [
        {"region": "Jammu and Kashmir", "lat": 34.08, "lon": 74.79},
        {"region": "Uttarakhand", "lat": 30.07, "lon": 79.01},
        {"region": "Himachal Pradesh", "lat": 31.10, "lon": 77.17},
        {"region": "Gujarat", "lat": 22.30, "lon": 70.80},
        {"region": "Delhi NCR", "lat": 28.70, "lon": 77.10},
        {"region": "Bihar", "lat": 25.59, "lon": 85.13},
        {"region": "Assam", "lat": 26.15, "lon": 91.77},
    ]
}

descriptions = {
    "flood": [
        "River overflowed due to heavy rainfall. Homes submerged. Medical access blocked.",
        "Flash floods triggered by monsoon. Villages evacuated. Roads washed away.",
        "Dam overflow causing downstream flooding. Multiple villages affected.",
        "Urban flooding due to inadequate drainage. Traffic paralyzed. Power outage reported.",
        "Glacial lake burst flooding nearby settlements. Rescue operations underway.",
        "Continuous rainfall for 72 hours. Low-lying areas inundated. Schools closed.",
        "Coastal flooding due to high tide and heavy rain. Fishing communities stranded.",
        "River breach affecting agricultural land. Crops destroyed. Livestock lost.",
        "Flash floods in hilly terrain. Landslides blocking rescue routes.",
        "Waterlogging in residential areas. Contaminated water supply. Disease outbreak risk.",
    ],
    "cyclone": [
        "Cyclone caused infrastructure damage and power outages. Trees uprooted.",
        "Severe cyclonic storm with wind speeds 120 kmph. Coastal villages evacuated.",
        "Cyclone landfall imminent. Fishermen advised not to venture into sea.",
        "Post-cyclone assessment shows extensive crop damage. Relief camps established.",
        "Cyclone aftermath: Communication towers down. Emergency services stretched.",
        "Very severe cyclonic storm causing storm surge. Embankments breached.",
        "Cyclone trajectory changed. Densely populated areas now in path.",
        "Pre-cyclone evacuation completed. 50,000 people in shelters.",
        "Cyclone weakening but heavy rainfall continues. Flood threat persists.",
        "Cyclone-induced flooding in multiple districts. Navy deployed for rescue.",
    ],
    "fire": [
        "Forest fire spreading rapidly due to dry conditions. Wildlife threatened.",
        "Industrial fire reported. Chemical smoke hazard. Area cordoned off.",
        "Slum fire destroys 200 homes. Families rendered homeless.",
        "Market fire causes extensive property damage. No casualties reported.",
        "Wildfire approaching residential areas. Evacuation orders issued.",
        "Electrical short circuit triggers building fire. Residents trapped on upper floors.",
        "Oil depot fire contained after 12 hours. Environmental damage assessed.",
        "Agricultural fire spreading to nearby villages. Firefighting aircraft deployed.",
        "High-rise residential fire. Fire brigade struggles with water pressure.",
        "Factory fire with toxic fumes. Nearby schools evacuated as precaution.",
    ],
    "earthquake": [
        "Earthquake of magnitude 5.8 felt across region. Buildings evacuated.",
        "Tremors cause panic. Minor structural damage to older buildings reported.",
        "Strong earthquake jolts region. Aftershocks expected. Stay vigilant.",
        "Moderate earthquake disrupts normal life. Metro services suspended.",
        "Seismic activity detected. Residents advised to stay outdoors temporarily.",
        "Earthquake triggers landslides in hilly areas. Roads blocked.",
        "Minor earthquake felt. No damage reported. Geological survey underway.",
        "Powerful earthquake causes building collapses. Search and rescue ongoing.",
        "Earthquake swarm detected. Multiple tremors over 24 hours.",
        "Shallow earthquake causes widespread damage. Hospitals overwhelmed.",
    ]
}

severities = ["low", "medium", "high", "critical"]
sources = ["gov_report", "news", "social_media", "ngo_report", "citizen_report", "satellite", "sensor_network"]

# Base timestamp (30 days ago from now)
base_time = datetime.now() - timedelta(days=30)

def generate_events(count=100):
    events = []
    event_types = list(regions_data.keys())
    
    for i in range(1, count + 1):
        event_type = random.choice(event_types)
        location = random.choice(regions_data[event_type])
        
        # Add slight randomization to coordinates for variety
        lat = round(location["lat"] + random.uniform(-0.5, 0.5), 4)
        lon = round(location["lon"] + random.uniform(-0.5, 0.5), 4)
        
        # Generate timestamp (spread across 30 days)
        timestamp = base_time + timedelta(
            days=random.randint(0, 30),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59)
        )
        
        event = {
            "event_id": f"evt_{i:03d}",
            "event_type": event_type,
            "region": location["region"],
            "severity": random.choice(severities),
            "description": random.choice(descriptions[event_type]),
            "lat": lat,
            "lon": lon,
            "source": random.choice(sources),
            "timestamp": int(timestamp.timestamp())
        }
        
        events.append(event)
    
    return events

# Generate 100 events
events = generate_events(100)

# Sort by timestamp for better readability
events.sort(key=lambda x: x["timestamp"])

# Print statistics
print("=== Generated Disaster Events Dataset ===\n")
print(f"Total Events: {len(events)}\n")

event_type_counts = {}
severity_counts = {}
region_counts = {}

for event in events:
    event_type_counts[event["event_type"]] = event_type_counts.get(event["event_type"], 0) + 1
    severity_counts[event["severity"]] = severity_counts.get(event["severity"], 0) + 1
    region_counts[event["region"]] = region_counts.get(event["region"], 0) + 1

print("Event Type Distribution:")
for event_type, count in sorted(event_type_counts.items()):
    print(f"  {event_type}: {count}")

print("\nSeverity Distribution:")
for severity, count in sorted(severity_counts.items()):
    print(f"  {severity}: {count}")

print("\nTop 5 Regions:")
for region, count in sorted(region_counts.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f"  {region}: {count}")

print("\n" + "="*50)
print("\n# Copy the events list below for your project:\n")
print("events = " + json.dumps(events, indent=2))

# Optionally save to file
with open("disaster_events.json", "w") as f:
    json.dump(events, f, indent=2)
print("\n✓ Data also saved to 'disaster_events.json'")