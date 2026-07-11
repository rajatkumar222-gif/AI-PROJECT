import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import time

# --- Configuration ---
W_CAM, H_CAM = 640, 480
FRAME_REDUCTION = 100  # Margin to reach screen edges easily
SMOOTH_FACTOR = 20   # Higher value = smoother but slower cursor
# ---------------------

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)
mp_draw = mp.solutions.drawing_utils

# Get Screen Size
W_SCREEN, H_SCREEN = pyautogui.size()

def main():
    cap = cv2.VideoCapture(0)
    cap.set(3, W_CAM)
    cap.set(4, H_CAM)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    pTime = 0
    pLocX, pLocY = 0, 0
    cLocX, cLocY = 0, 0

    print("AI Mouse Started... Press 'q' to exit.")
    
    # Disable FailSafe for smoother accidental edge movements (Optional)
    # pyautogui.FAILSAFE = False

    while True:
        success, img = cap.read()
        if not success:
            break

        img = cv2.flip(img, 1)
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(imgRGB)
        
        # Draw usable frame area
        cv2.rectangle(img, (FRAME_REDUCTION, FRAME_REDUCTION), 
                      (W_CAM - FRAME_REDUCTION, H_CAM - FRAME_REDUCTION), 
                      (255, 0, 255), 2)

        if results.multi_hand_landmarks:
            for handLms in results.multi_hand_landmarks:
                landmarks = handLms.landmark
                
                # Get Index Finger Tip (8) and Thumb Tip (4)
                # We normalize coordinates based on the camera resolution
                idx_x, idx_y = int(landmarks[8].x * W_CAM), int(landmarks[8].y * H_CAM)
                thumb_x, thumb_y = int(landmarks[4].x * W_CAM), int(landmarks[4].y * H_CAM)

                # 1. Map Coordinates (Webcam -> Screen)
                # We use np.interp to map the index finger tip position from the camera frame 
                # (minus the margin) to the full screen resolution.
                x3 = np.interp(idx_x, (FRAME_REDUCTION, W_CAM - FRAME_REDUCTION), (0, W_SCREEN))
                y3 = np.interp(idx_y, (FRAME_REDUCTION, H_CAM - FRAME_REDUCTION), (0, H_SCREEN))

                # 2. Smoothing
                cLocX = pLocX + (x3 - pLocX) / SMOOTH_FACTOR
                cLocY = pLocY + (y3 - pLocY) / SMOOTH_FACTOR

                # 3. Move Mouse
                pyautogui.moveTo(cLocX, cLocY)
                cv2.circle(img, (idx_x, idx_y), 15, (255, 0, 255), cv2.FILLED)
                
                pLocX, pLocY = cLocX, cLocY

                # 4. Click Detection (Distance between Thumb and Index)
                # Calculate Euclidean distance
                length = np.hypot(idx_x - thumb_x, idx_y - thumb_y)
                
                # If distance is small (threshold ~30 pixels), click
                if length < 35:
                    cv2.circle(img, (idx_x, idx_y), 15, (0, 255, 0), cv2.FILLED)
                    pyautogui.click()
                    # Add a small delay to prevent double-clicking too fast
                    time.sleep(0.1)

        # FPS
        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime
        cv2.putText(img, f"FPS: {int(fps)}", (20, 50), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

        cv2.imshow("AI Gesture Mouse", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
