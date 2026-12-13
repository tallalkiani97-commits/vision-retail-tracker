"""Centroid tracker with stable IDs and disappeared-object handling."""
from __future__ import annotations
from dataclasses import dataclass
from math import hypot

@dataclass
class Track:
    object_id: int
    box: tuple[int, int, int, int]
    frames_seen: int = 1
    missed: int = 0

class CentroidTracker:
    def __init__(self, max_distance: float = 80.0, max_missed: int = 12):
        self.max_distance = max_distance
        self.max_missed = max_missed
        self.next_id = 1
        self.tracks: dict[int, Track] = {}

    @staticmethod
    def _center(box):
        x, y, w, h = box
        return (x + w / 2, y + h / 2)

    def update(self, boxes: list[tuple[int, int, int, int]]) -> list[Track]:
        if not boxes:
            for track in self.tracks.values(): track.missed += 1
            self.tracks = {k: v for k, v in self.tracks.items() if v.missed <= self.max_missed}
            return list(self.tracks.values())
        unmatched = set(range(len(boxes)))
        for track in sorted(self.tracks.values(), key=lambda t: t.object_id):
            if not unmatched: break
            tx, ty = self._center(track.box)
            best = min(unmatched, key=lambda i: hypot(self._center(boxes[i])[0] - tx, self._center(boxes[i])[1] - ty))
            bx, by = self._center(boxes[best])
            if hypot(bx - tx, by - ty) <= self.max_distance:
                track.box = boxes[best]; track.frames_seen += 1; track.missed = 0; unmatched.remove(best)
            else:
                track.missed += 1
        for index in unmatched:
            self.tracks[self.next_id] = Track(self.next_id, boxes[index])
            self.next_id += 1
        self.tracks = {k: v for k, v in self.tracks.items() if v.missed <= self.max_missed}
        return list(self.tracks.values())
