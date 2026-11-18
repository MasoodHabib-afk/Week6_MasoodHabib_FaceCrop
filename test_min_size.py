
from types import SimpleNamespace
import numpy as np

from face_crop import crop_face


class FakeDetector:
    def detect(self, image):
        box = SimpleNamespace(
            origin_x=100,
            origin_y=100,
            width=40,
            height=40,
        )
        detection = SimpleNamespace(bounding_box=box)
        return SimpleNamespace(detections=[detection])


image = np.zeros((400, 400, 3), dtype=np.uint8)
crop, bbox, status = crop_face(image, FakeDetector())

print("Status:", status)
assert crop is None
assert status == "Face smaller than 60 pixels"
print("60-pixel minimum rule: PASSED")
