from vision_tracking.centroid import CentroidTracker
from vision_tracking.events import crossed_horizontal

def test_id_survives_small_motion():
    tracker = CentroidTracker(max_distance=30)
    first = tracker.update([(10, 10, 20, 20)])
    second = tracker.update([(16, 12, 20, 20)])
    assert first[0].object_id == second[0].object_id
    assert second[0].frames_seen == 2

def test_new_object_gets_new_id():
    tracker = CentroidTracker(max_distance=15)
    assert tracker.update([(10, 10, 20, 20)])[0].object_id == 1
    tracks = tracker.update([(100, 100, 20, 20)])
    assert {track.object_id for track in tracks} == {1, 2}

def test_line_crossing():
    assert crossed_horizontal(40, 55, 50)
    assert not crossed_horizontal(40, 45, 50)
