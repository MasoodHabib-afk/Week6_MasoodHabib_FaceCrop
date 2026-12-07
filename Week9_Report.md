# IPMD Week 9 Validation Report

Name: Masood Habib
Track: Applied AI / Visual AI
Date: December 6, 2026

## 1. What I Completed

I extended the existing batch face cropping pipeline
to capture and process real camera frames from a
10-second window using OpenCV.

The implementation records actual camera capture
timestamps instead of simulated timestamps and
reuses the existing BlazeFace cropping module.

## 2. Real Camera Validation

| Test | Frames | Successful Crops | Holds |
| --- | --- | --- | --- |
| Normal camera test 1 | 10 | 10 | 0 |
| Normal camera test 2 | 10 | 10 | 0 |
| Covered camera test | 10 | 5 | 5 |
| Total | 30 | 25 | 5 |

During the third test, I covered the camera for the
first five seconds and uncovered it for the remaining
five seconds.

Frames 1 through 5 were correctly recorded as hold.
Frames 6 through 10 were successfully processed.

This confirms that the pipeline handles missing faces
and resumes processing when a detectable face returns.

## 3. Crown Manifest Field Comparison

| Field | Implementation | Verification |
| --- | --- | --- |
| batch_id | Unique UUID string | Present |
| submitter | Masood Habib | Present |
| window_start | ISO 8601 timestamp with timezone | Present |
| frames | Array of frame records | Present |
| file | Original frame filename | Present |
| timestamp | Actual camera capture timestamp | Present |
| face_detected | Boolean indicating usable crop | Present |
| status | success or hold | Present |

All fields requested in the assignment are present.
The official Crown schema is still needed to confirm
exact field types, naming conventions, accepted status
values, and worker-side compatibility.

## 4. Repository

The canonical repository for my assignments is:

https://github.com/MasoodHabib-afk/Week6_MasoodHabib_FaceCrop

I will continue using this repository for subsequent
assignments unless instructed otherwise.

## 5. Blockers and Limitations

- Full Crown worker compatibility remains unverified.
- The v2 inference model interface is still unavailable.
- Camera timestamps represent frame acquisition by
  OpenCV rather than hardware-level sensor timestamps.
- Personal camera frames and face crops are excluded
  from GitHub for privacy.

## 6. What's Next

Validate the manifest against the official Crown
intake schema and integrate the downstream inference
model once its interface is available.
