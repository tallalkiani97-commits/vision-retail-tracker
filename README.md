# Vision Retail Tracker

A modular video-analytics prototype that turns object detections into stable IDs and leaves room for retail events such as queue counts, line crossings, and dwell-time analysis.

## Why this project

Detection answers “what is in this frame?” Tracking answers “is this the same object as before?” Product teams need the second layer to build useful video analytics without counting the same object repeatedly.

## Case study

**Problem:** Retail and warehouse workflows often need counts and movement events from camera streams, not just isolated bounding boxes.

**Approach:** An optional Ultralytics YOLO adapter produces frame-level boxes. A dependency-light centroid tracker matches nearby boxes, maintains stable IDs, expires missing tracks, and exposes a line-crossing helper for downstream events.

**Result:** The core tracker is testable without model weights. When the optional model dependency is installed, the video script writes an annotated MP4 with IDs.

## Run it locally

Run these commands in a terminal after cloning the repository. You need Python 3.10+, Git, and `pip`.

```bash
git clone https://github.com/tallalkiani97-commits/vision-retail-tracker.git
cd vision-retail-tracker
```

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev,model]"
pytest -q
python scripts/make_sample_video.py
python scripts/track_video.py data/sample_tracking.mp4 --model yolo11n.pt
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev,model]"
pytest -q
python scripts/make_sample_video.py
python scripts/track_video.py data/sample_tracking.mp4 --model yolo11n.pt
```

The first model run may download weights. Use only footage you have permission to process.

## Included dataset

A small synthetic fixture is committed under [`data/`](data/). See [`data/README.md`](data/README.md) and [`data/manifest.json`](data/manifest.json) for provenance and reproduction instructions. It is included for reproducible smoke tests, not for accuracy claims.

## Architecture

```text
video frame → detector → bounding boxes → centroid tracker → stable IDs → events/overlay
```

## Engineering decisions

- **Detector/tracker separation:** model choice can change without rewriting ID logic.
- **Small core:** matching and disappearance rules are easy to inspect and test.
- **Optional heavy dependency:** unit tests do not require model weights or a GPU.

## Evaluation plan

A real deployment should measure detection precision/recall, ID switches, track fragmentation, count accuracy, latency, and behavior under occlusion and camera changes. Event metrics should be evaluated against time-stamped ground truth.

## Limitations

The baseline uses centroid distance and can fail with crowded scenes, long occlusions, rapid motion, or crossing objects. It is a portfolio prototype, not a security or surveillance product. Privacy, retention, consent, access control, and bias review are required for real deployments.

## Sources

See [RESEARCH.md](RESEARCH.md) for the research record and primary links.

## Stack

Python · OpenCV · NumPy · Ultralytics YOLO (optional) · pytest
