import argparse
from pathlib import Path
import cv2

p = argparse.ArgumentParser()
p.add_argument("--out", default="data/sample_tracking.mp4")
a = p.parse_args()
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
width, height, fps, frames = 640, 360, 20, 120
writer = cv2.VideoWriter(a.out, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
for i in range(frames):
    frame = (245 * __import__("numpy").ones((height, width, 3), dtype="uint8"))
    x1 = 40 + 3 * i
    y1 = 100 + int(18 * __import__("math").sin(i / 12))
    x2 = 520 - 2 * i
    y2 = 230 + int(20 * __import__("math").cos(i / 15))
    cv2.rectangle(frame, (x1, y1), (x1 + 48, y1 + 48), (40, 110, 220), -1)
    cv2.circle(frame, (x2, y2), 24, (50, 170, 70), -1)
    cv2.putText(frame, "synthetic object A", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, .6, (20, 20, 20), 2)
    cv2.putText(frame, "synthetic object B", (20, 55), cv2.FONT_HERSHEY_SIMPLEX, .6, (20, 20, 20), 2)
    writer.write(frame)
writer.release()
print(a.out)
