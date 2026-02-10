from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "vehicles.detected",
    bootstrap_servers=["localhost:9092"],
    auto_offset_reset="earliest",               # 🔥 IMPORTANT
    enable_auto_commit=True,
    group_id="violation-engine-group-v2",       # 🔥 NEW GROUP
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

def consume_vehicle_events():
    for msg in consumer:
        print("📥 Vehicle event received from Kafka")
        yield msg.value