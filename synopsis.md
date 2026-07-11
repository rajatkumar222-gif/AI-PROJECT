# Synopsis: Jarvis AI Gesture Control

## 1. Project Title
**Jarvis: AI-Driven Touchless Computer Interaction System**

## 2. Abstract
The "Jarvis" project is an advanced human-computer interaction (HCI) system that enables users to control their PC using hand gestures. By leveraging computer vision and machine learning frameworks, the system translates real-time hand movements into mouse actions (movement, clicking, and dragging), providing a seamless touchless experience.

## 3. Problem Statement
Traditional input devices like mice and keyboards require physical contact and desk space. In scenarios like presentations, medical environments, or for users with physical disabilities, touch-based interaction can be limiting or unhygienic. There is a need for a robust, low-latency, and intuitive touchless interface.

## 4. Proposed Solution
Jarvis utilizes a standard webcam to capture hand movements. It employs the **MediaPipe** framework for 21-point skeletal hand tracking and **OpenCV** for real-time image processing. The extracted landmark coordinates are mapped to screen resolution using **PyAutoGUI**, allowing for high-precision cursor control and gesture-based interaction.

## 5. Technology Stack
- **Language**: Python 3.x
- **Computer Vision**: OpenCV
- **Hand Tracking**: MediaPipe (ML-based landmark detection)
- **GUI Automation**: PyAutoGUI
- **Numerical Processing**: NumPy

## 6. System Architecture & Modules

### A. Frame Acquisition & Pre-processing
Captured video frames are mirrored for intuitive control and converted to RGB format for MediaPipe processing.

### B. Hand Detection & Landmark Extraction
The system identifies 21 specific landmarks on the hand. Key points used include:
- **Index Tip (8)**: Primary cursor controller.
- **Thumb Tip (4)**: Used in conjunction with Index Tip for clicking/dragging gestures.

### C. Coordinate Mapping & Smoothing
Webcam coordinates (640x480) are interpolated to the user's screen resolution. An **Exponential Moving Average (EMA)** smoothing algorithm is applied to prevent cursor jitter.

### D. Gesture Interaction Logic
- **Moving Mode**: Single index finger up.
- **Click Mode**: Pinch gesture (distance between thumb and index < threshold).
- **Drag & Drop**: Sustained pinch to hold, release to drop.

## 7. Key Features
- **Low Latency**: Real-time processing optimized for standard hardware.
- **Sci-Fi HUD**: Interactive visual feedback with hand skeleton and active zone overlays.
- **Adaptive Precision**: Smoothened cursor movement for granular control.
- **Cross-Platform**: Built on Python, compatible across major operating systems.

## 8. Future Scope
- **Multi-Hand Support**: Enabling two-handed gestures for zooming and rotating.
- **Custom Gesture Engine**: allowing users to map specific hand signs to keyboard shortcuts.
- **Enhanced HUD**: Adding a full holographic-style UI transition.
