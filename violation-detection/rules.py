def detect_violations(event):
    violations = []

    vehicles = event.get("vehicles", [])

    # Rule 1: Too many vehicles in frame (congestion / lane violation proxy)
    if len(vehicles) > 6:
        violations.append({
            "type": "HIGH_DENSITY",
            "severity": "MEDIUM",
            "description": "Too many vehicles in a single frame"
        })

    # Rule 2: Heavy vehicle present (zone restriction placeholder)
    for v in vehicles:
        if v["class"] in [5, 7]:  # bus, truck
            violations.append({
                "type": "HEAVY_VEHICLE_ZONE",
                "severity": "LOW",
                "description": "Heavy vehicle detected"
            })
            break

    return violations