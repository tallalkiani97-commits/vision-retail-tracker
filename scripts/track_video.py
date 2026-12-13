import argparse
from pathlib import Path
import cv2
from vision_tracking.centroid import CentroidTracker

p = argparse.ArgumentParser(description="Track model detections in a video")
p.add_argument("source")
p.add_argument("--model", default="yolo11n.pt")
p.add_argument("--out", default="outputs/tracked.mp4")
p.add_argument("--confidence", type=float, default=.35)
a = p.parse_args()
try:
    from ultralytics import YOLO
except ImportError as exc:
    raise SystemExit("Install the optional model extra: pip install -e '.[model]'") from exc
model = YOLO(a.model)
cap = cv2.VideoCapture(a.source)
if not cap.isOpened(): raise SystemExit(f"Could not open source: {a.source}")
width, height = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS) or 25
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
writer = cv2.VideoWriter(a.out, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
tracker = CentroidTracker(); frames = 0
while True:
    ok, frame = cap.read()
    if not ok: break
    result = model(frame, conf=a.confidence, verbose=False)[0]
    boxes = []
    for box in result.boxes.xyxy.cpu().numpy().astype(int):
        x1, y1, x2, y2 = box.tolist(); boxes.append((x1, y1, x2-x1, y2-y1))
    for track in tracker.update(boxes):
        x, y, w, h = track.box
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 220, 80), 2)
        cv2.putText(frame, f"ID {track.object_id}", (x, max(18, y-6)), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 150, 0), 2)
    writer.write(frame); frames += 1
cap.release(); writer.release()
print(f"frames={frames}"); print(f"output={a.out}")
