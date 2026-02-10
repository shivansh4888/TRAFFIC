from kafka import KafkaConsumer
import json
import base64
import numpy as np
import cv2

consumer = KafkaConsumer(
    "frames.raw",
    bootstrap_servers=["localhost:9092"],
    auto_offset_reset="latest",
    enable_auto_commit=True,
    group_id="vehicle-detection-group",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

def consume_frames():
    for msg in consumer:
        print("📥 Frame received from Kafka")  # DEBUG (CRITICAL)
        frame_data = msg.value

        frame_bytes = base64.b64decode(frame_data["frame"])
        np_arr = np.frombuffer(frame_bytes, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        yield frame_data, frame