# Week6_MasoodHabib_FaceCrop

## Overview
A standalone Visual AI face detection and cropping module for IPMD's Mood Signal Front Layer.

The module uses MediaPipe BlazeFace short-range to detect faces, validate bounding boxes, apply padding, and prepare face crops for downstream inference.

## Features
- BlazeFace short-range face detection
- Maximum one face crop per image
- Rejects images with zero or multiple detected faces
- Rejects detected bounding boxes smaller than 60 pixels in either dimension
- Applies 10% padding around detected faces
- Clips crop coordinates to image boundaries
- Converts the cropped image to normalized 224 x 224 RGB input

## Installation
Create a Python virtual environment and install dependencies:

    python -m pip install mediapipe opencv-contrib-python numpy pillow

Download the BlazeFace short-range model from:
https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite

Place the model in the project directory.

## Usage
Run:

    python face_crop.py path/to/image.jpg

The program saves a successful crop as face_crop_output.jpg and prints the detection status and bounding box.

## Validation Results

| Scenario | Observed result |
| --- | --- |
| Single face | Successfully detected and cropped |
| No face | No face detected |
| Small face | No face detected |
| Multiple faces | Multiple faces detected and rejected |
| Poor lighting | Successfully detected and cropped |
| Simulated 40 x 40 bounding box | Rejected by the 60-pixel minimum rule |

The small-face image was not detected by BlazeFace, so it did not exercise the minimum-size rejection logic directly.

## Inference Integration
The inference_step function prepares a normalized 224 x 224 RGB array for downstream processing. It does not execute IPMD's actual v2 mood inference model. Integration with that model requires its interface and model assets.

## Privacy
Personal test photos and generated crops are excluded from Git using .gitignore.
