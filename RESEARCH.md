# Research notes

Object tracking converts detections across frames into persistent identities. IBM describes tracking as preserving an object's continuity through a video sequence. Ultralytics lists inventory management, queue management, retail loss prevention, and driver monitoring as practical workflows that use detection and tracking.

This repository separates a detector from the tracker. The optional Ultralytics adapter supplies detections, while the centroid tracker and event logic remain small enough to test without downloading model weights.

Sources:

- [IBM — Object tracking and Computer Vision applications](https://www.ibm.com/think/topics/computer-vision)
- [Ultralytics — Real-world Computer Vision use cases](https://www.ultralytics.com/use-cases)
- [Ultralytics — Steps of a Computer Vision project](https://docs.ultralytics.com/guides/steps-of-a-cv-project)
