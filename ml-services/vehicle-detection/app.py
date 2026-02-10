from kafka_consumer import consume_frames
from detector import detect_vehicles
from kafka_producer import send_detection

print("🚗 Vehicle Detection Service Started")

FRAME_SKIP = 1
frame_count = 0

for meta, frame in consume_frames():
    frame_count += 1
    print("📥 Frame received:", frame_count)

    detections = detect_vehicles(frame)

    output = {
        "frame_id": meta["frame_id"],
        "camera_id": meta["camera_id"],
        "timestamp": meta["timestamp"],
        "vehicles": detections
    }

    send_detection(output)
    print("🚘 Vehicles detected:", len(detections))