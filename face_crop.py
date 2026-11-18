from pathlib import Path
import argparse

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


MODEL_PATH = Path(__file__).parent / "blaze_face_short_range.tflite"
MIN_FACE_SIZE = 60
PADDING = 0.10


def crop_face(image, detector):
    """Detect one face and return a padded crop and its bounding box."""
    height, width = image.shape[:2]

    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    result = detector.detect(mp_image)

    if not result.detections:
        return None, None, "No face detected"

    if len(result.detections) > 1:
        return None, None, "Multiple faces detected"

    bbox = result.detections[0].bounding_box

    if bbox.width < MIN_FACE_SIZE or bbox.height < MIN_FACE_SIZE:
        return None, None, "Face smaller than 60 pixels"

    pad_x = round(bbox.width * PADDING)
    pad_y = round(bbox.height * PADDING)

    x1 = max(0, bbox.origin_x - pad_x)
    y1 = max(0, bbox.origin_y - pad_y)
    x2 = min(width, bbox.origin_x + bbox.width + pad_x)
    y2 = min(height, bbox.origin_y + bbox.height + pad_y)

    if x2 <= x1 or y2 <= y1:
        return None, None, "Invalid bounding box"

    crop = image[y1:y2, x1:x2].copy()
    return crop, (x1, y1, x2, y2), "Success"


def inference_step(face_crop):
    """
    Standalone inference handoff demonstration.
    Replace this with the IPMD v2 inference model when available.
    """
    rgb = cv2.cvtColor(face_crop, cv2.COLOR_BGR2RGB)
    model_input = cv2.resize(rgb, (224, 224))
    model_input = model_input.astype(np.float32) / 255.0
    return model_input


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("image", help="Path to an input image")
    parser.add_argument("--output", default="face_crop_output.jpg")
    args = parser.parse_args()

    image = cv2.imread(args.image)
    if image is None:
        raise SystemExit(f"Could not read image: {args.image}")

    options = vision.FaceDetectorOptions(
        base_options=python.BaseOptions(model_asset_path=str(MODEL_PATH)),
        running_mode=vision.RunningMode.IMAGE,
        min_detection_confidence=0.5,
    )

    with vision.FaceDetector.create_from_options(options) as detector:
        crop, bbox, status = crop_face(image, detector)

    print("Status:", status)

    if crop is None:
        return

    cv2.imwrite(args.output, crop)
    model_input = inference_step(crop)

    print("Bounding box:", bbox)
    print("Saved crop:", args.output)
    print("Inference input shape:", model_input.shape)
    print("Inference handoff prepared (no v2 model prediction performed).")


if __name__ == "__main__":
    main()
