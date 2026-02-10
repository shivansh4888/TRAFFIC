from kafka_consumer import consume_vehicle_events
from kafka_producer import send_violation
from rules import detect_violations

print("🚨 Violation Detection Engine Started")

for event in consume_vehicle_events():
    violations = detect_violations(event)

    if not violations:
        continue

    output = {
        "frame_id": event["frame_id"],
        "camera_id": event["camera_id"],
        "timestamp": event["timestamp"],
        "violations": violations
    }

    send_violation(output)
    print("🚨 Violations detected:", violations)