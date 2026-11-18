# IPMD Week 6 Report
**Name:** Masood Habib
**Track:** Applied AI / Visual AI
**Project:** Week6_MasoodHabib_FaceCrop
**Date:** November 17, 2026

## 1. What I Completed

I implemented a standalone face detection and cropping module for the Mood Signal Front Layer using MediaPipe BlazeFace short-range.

The module:
- Detects faces and accepts only images with exactly one detected face.
- Applies 10% padding around the detected face.
- Rejects bounding boxes smaller than 60 pixels in either dimension.
- Clips crop coordinates to the image boundaries.
- Saves the cropped face and prepares a normalized 224 x 224 RGB array for downstream inference.

## 2. Testing and Results

| Test | Observed result |
| --- | --- |
| Single face | Successfully detected and cropped |
| No face | No face detected |
| Small face | No face detected |
| Multiple faces | Multiple faces detected and rejected |
| Poor lighting | Successfully detected and cropped |
| Simulated 40 x 40 face box | Rejected by the minimum-size rule |

The small-face test was not detected by BlazeFace. I separately verified the 60-pixel rule using a simulated bounding box.

The poor-lighting test used an image darkened to approximately 15% brightness. The detector still produced a successful crop.

## 3. What's Next

Connect the face crop output to the IPMD v2 inference interface once the required model and integration specifications are available.

## 4. Blockers and Limitations

The current inference step prepares the image for downstream processing but does not run the IPMD v2 mood prediction model.

The small-face test also showed that BlazeFace may fail to detect very small faces.

## 5. Deliverables

- face_crop.py
- test_min_size.py
- BlazeFace short-range model
- README.md
- Week6_Report.md
