# IPMD Week 7 Batch Mode Report

Name: Masood Habib
Track: Applied AI / Visual AI
Date: November 29, 2026

## 1. What I Completed

I extended the previously approved BlazeFace face cropping
module to support batch processing for a 10-second window.

The implementation accepts a folder containing 1 to 10
frames, processes each frame using BlazeFace short-range,
and saves valid face crops. Frames without a valid face
crop are recorded as hold.

The module generates a manifest.json containing:
- batch_id
- submitter
- window_start
- file
- timestamp
- face_detected
- status

The existing one-face rule, 10% padding, 60-pixel minimum,
and image boundary checks remain unchanged.

## 2. Validation Results

| Test | Observed Result | Outcome |
| --- | --- | --- |
| 10-frame batch | 6 successful crops, 4 holds | Passed |
| Single-frame batch | 1 successful crop | Passed |
| Empty batch | Rejected | Passed |
| 11-frame batch | Rejected | Passed |
| No-face frames | Recorded as hold | Passed |
| Multiple faces | Recorded as hold | Passed |
| Small face | Recorded as hold | Passed |
| Poor lighting | Successfully cropped | Passed |
| JSON manifest | Required fields generated | Passed |

The 10-frame test used previously collected and modified
images to simulate a 10-second window.

## 3. Design Decisions

The BlazeFace detector is initialized once per batch
rather than separately for every frame.

Frames are processed in filename order, with timestamps
assigned at one-second intervals beginning at window_start.

The face_detected field indicates whether a valid face
crop was obtained. Unusable frames are recorded as hold.

## 4. Blockers and Limitations

Exact compatibility with the Crown batch worker intake
schema remains unverified because the complete schema
has not been provided.

The timestamps used during testing are simulated rather
than actual camera capture timestamps.

The v2 inference connection remains blocked until the
model interface becomes available.

## 5. What's Next

Verify the manifest against the official Crown intake
schema and connect the module to downstream inference
once the required interface is available.
