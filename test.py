import requests
import json

print("Downloading planes from OpenSky API...")

try:
    response = requests.get(
        "https://opensky-network.org/api/states/all",
        timeout=10
    )
    states = response.json().get("states", [])

    with open("planes.json", "w") as f:
        json.dump(states, f)

    print(f"✓ Saved {len(states)} planes to planes.json")
    print(f"File size: {len(json.dumps(states))} bytes")

except Exception as e:
    print(f"✗ Error: {e}")