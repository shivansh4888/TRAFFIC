from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # lightweight & fast

def detect_vehicles(frame):
    results = model(frame, conf=0.4, classes=[2, 3, 5, 7])
    detections = []

    for r in results:
        for box in r.boxes:
            detections.append({
                "class": int(box.cls),
                "confidence": float(box.conf),
                "bbox": box.xyxy.tolist()
            })

    return detections