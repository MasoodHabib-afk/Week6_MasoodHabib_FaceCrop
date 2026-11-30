
import argparse
import json
import uuid
from pathlib import Path
from datetime import datetime, timedelta

import cv2
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from face_crop import crop_face, MODEL_PATH


MAX_FRAMES = 10
WINDOW_SECONDS = 10
SUBMITTER = "Masood Habib"


def process_batch(input_folder, output_folder, window_start):

    input_folder = Path(input_folder)
    output_folder = Path(output_folder)

    # Collect image frames
    frames = sorted(
        file for file in input_folder.iterdir()
        if file.is_file()
        and file.suffix.lower() in {".jpg", ".jpeg", ".png"}
    )

    # Validate batch size
    if not 1 <= len(frames) <= MAX_FRAMES:
        raise ValueError("Batch must contain 1 to 10 frames.")

    output_folder.mkdir(parents=True, exist_ok=True)

    manifest = {
        "batch_id": str(uuid.uuid4()),
        "submitter": SUBMITTER,
        "window_start": window_start.isoformat(),
        "frames": []
    }

    # Initialize BlazeFace once for the entire batch
    options = vision.FaceDetectorOptions(
        base_options=python.BaseOptions(
            model_asset_path=str(MODEL_PATH)
        ),
        running_mode=vision.RunningMode.IMAGE,
        min_detection_confidence=0.5
    )

    with vision.FaceDetector.create_from_options(options) as detector:

        for index, frame in enumerate(frames):

            timestamp = window_start + timedelta(seconds=index)
            image = cv2.imread(str(frame))

            if image is None:
                crop = None
                status = "Unreadable image"
            else:
                crop, bbox, status = crop_face(image, detector)

            face_detected = crop is not None

            if face_detected:
                crop_path = output_folder / f"crop_{frame.stem}.jpg"

                if not cv2.imwrite(str(crop_path), crop):
                    raise IOError(f"Could not save {crop_path}")

            frame_record = {
                "file": frame.name,
                "timestamp": timestamp.isoformat(),
                "face_detected": face_detected,
                "status": "success" if face_detected else "hold"
            }

            manifest["frames"].append(frame_record)

            print(f"{frame.name}: {status}")

    # Save batch manifest
    manifest_path = output_folder / "manifest.json"

    with open(manifest_path, "w") as file:
        json.dump(manifest, file, indent=4)

    successful = sum(
        frame["face_detected"]
        for frame in manifest["frames"]
    )

    print("\nBatch processing completed")
    print("Total frames:", len(frames))
    print("Successful crops:", successful)
    print("Hold frames:", len(frames) - successful)
    print("Manifest saved:", manifest_path)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("input_folder")
    parser.add_argument("--output", default="batch_output")
    parser.add_argument("--window-start", required=True)

    args = parser.parse_args()

    window_start = datetime.fromisoformat(args.window_start)

    if window_start.tzinfo is None:
        parser.error("Window start must include a timezone offset.")

    process_batch(
        args.input_folder,
        args.output,
        window_start
    )
