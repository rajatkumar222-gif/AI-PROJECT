# Perfect Prompt for Sci-Fi Gesture Interface

## Role
Act as a Senior Computer Vision Engineer and UI/UX Designer specialized in HCI (Human-Computer Interaction).

## Task
Develop a "Tony Stark" style Hands-Free Gesture Control Interface using Python. The system must be fluid, latency-free, and visually futuristic.

## Requirements

### 1. Technology Stack
- **Language**: Python 3.10 or 3.11 (Crucial for MediaPipe compatibility).
- **Core Library**: `mediapipe` (Module: Hands) for 21-point skeletal tracking.
- **Computer Vision**: `opencv-python` for image processing and drawing.
- **Control**: `pyautogui` for mouse/keyboard simulation.
- **Math**: `numpy` for vector calculations.

### 2. Core Mechanics
- **Cursor Tracking**: Map the **Index Finger Tip** to the screen coordinates.
- **Smoothing (Crucial)**: Implement **Exponential Moving Average (EMA)** or Kalman Filter to remove jitter. The cursor should glide, not shake.
- **Resolution Mapping**: Map a smaller "Active Region" in the center of the camera frame to the full screen resolution to improve ergonomics (user doesn't have to reach edges of the camera view).

### 3. Gestures
- **Movement**: Index Finger extended.
- **Left Click**: Pinch **Thumb** and **Index Finger** together (Distance < 40px).
- **Drag & Drop**: Maintain Pinch and move hand. Release pinch to Drop.
- **No Action (Hover)**: Fist or All Fingers open (Configurable state).

### 4. Visuals (Iron Man HUD)
- **Skeleton**: Draw holographic connections between keys joints.
- **Fingertips**: Draw glowing circles on active fingertips.
- **Click Indicator**: Change color (e.g., Green to Red) when a pinch is detected.
- **FPS Counter**: Display high-tech FPS stats.

### 5. Architecture
- `Camera`: Threaded camera capture for max FPS.
- `HandDetector`: Wrapper for MediaPipe with helper methods (`findHands`, `findPosition`, `fingersUp`).
- `MouseController`: Handles mapping, smoothing, and clicking.
- `Main`: Infinite loop running the pipeline.

## Deliverables
- Fully commented, modular Python code.
- `requirements.txt`.
- A user guide for calibration.

## Constraints
- Handle "Camera Mirroring" (Moving hand right should move cursor right).
- Ensure "Fail-safe" (Corner mouse to exit).
