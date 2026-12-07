
import cv2
import time
import json
from pathlib import Path
from datetime import datetime

from batch_crop import process_batch


FRAME_COUNT = 10
WINDOW_SECONDS = 10

input_folder = Path("batch_test_real")
output_folder = Path("batch_output_real")

input_folder.mkdir(exist_ok=True)

# Remove old test frames before capturing a new window
for file in input_folder.glob("frame_*.jpg"):
    file.unlink()

# Open the MacBook camera
camera = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

if not camera.isOpened():
    raise RuntimeError("Could not open the camera.")

timestamps = {}

try:
    # Allow the camera to adjust its exposure
    for _ in range(15):
        camera.read()

    window_start = datetime.now().astimezone()
    start = time.monotonic()

    print("Capturing a real 10-second camera window...")

    for index in range(FRAME_COUNT):

        target = start + index

        while time.monotonic() < target:
            time.sleep(0.01)

        success, frame = camera.read()
        timestamp = datetime.now().astimezone()

        if time.monotonic() - start >= WINDOW_SECONDS:
            break

        if not success:
            print(f"Frame {index + 1}: capture failed")
            continue

        filename = f"frame_{index + 1:02d}.jpg"

        if not cv2.imwrite(str(input_folder / filename), frame):
            raise IOError(f"Could not save {filename}")

        timestamps[filename] = timestamp.isoformat()

        print(f"Captured {filename}: {timestamp.isoformat()}")

    remaining = WINDOW_SECONDS - (time.monotonic() - start)
    if remaining > 0:
        time.sleep(remaining)

finally:
    camera.release()

if not timestamps:
    raise RuntimeError("No camera frames were captured.")

print("\nCamera capture completed.")
print("Frames captured:", len(timestamps))

# Reuse the existing Week 7 batch processing module
process_batch(input_folder, output_folder, window_start)

# Replace simulated timestamps with actual capture timestamps
manifest_path = output_folder / "manifest.json"

with open(manifest_path) as file:
    manifest = json.load(file)

for frame in manifest["frames"]:
    frame["timestamp"] = timestamps[frame["file"]]

with open(manifest_path, "w") as file:
    json.dump(manifest, file, indent=4)

print("\nManifest updated with actual camera timestamps.")
print("Real camera window validation completed.")
