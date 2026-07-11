import cv2
import numpy as np
import time
import pyautogui
from hand_detector import HandDetector
from camera import Camera

def main():
    # --- Configuration ---
    wCam, hCam = 640, 480
    frameR = 80 # Frame Reduction (Active Zone) - Lower = Slower/Less Sensitive
    smoothening = 10  # EMA Factor (Higher = Smoother)
    
    pTime = 0
    plocX, plocY = 0, 0
    clocX, clocY = 0, 0
    is_dragging = False # State for Drag & Drop
    
    cap = cv2.VideoCapture(0)
    cap.set(3, wCam)
    cap.set(4, hCam)
    
    detector = HandDetector(maxHands=1)
    wScr, hScr = pyautogui.size()
    
    print("Welcome to Jarvis v1.0")
    print("Initializing HUD...")

    try:
        while True:
            # 1. Find Hand Landmarks
            success, img = cap.read()
            if not success: break
            
            # Mirror immediately for intuitive control
            img = cv2.flip(img, 1)
            
            img = detector.findHands(img)
            lmList, bbox = detector.findPosition(img)
            
            # 2. Check which fingers are up
            if len(lmList) != 0:
                x1, y1 = lmList[8][1:] # Index Tip
                x2, y2 = lmList[12][1:] # Middle Tip
                
                fingers = detector.fingersUp()
                
                # Draw Active Zone bounds
                cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR),
                              (255, 0, 255), 2)
                
                # 3. Moving Mode: Only Index Finger Up
                if fingers[1] == 1 and fingers[2] == 0:
                    
                    # 4. Convert Coordinates
                    x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
                    y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
                    
                    # 5. Smoothen Values (EMA)
                    clocX = plocX + (x3 - plocX) / smoothening
                    clocY = plocY + (y3 - plocY) / smoothening
                    
                    # 6. Move Mouse
                    pyautogui.moveTo(clocX, clocY)
                    cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
                    plocX, plocY = clocX, clocY

                # 7. Drag & Drop Logic (Pinch to Hold/Drag)
                # Check distance between Index (8) and Thumb (4)
                length, img, lineInfo = detector.findDistance(4, 8, img)
                
                # Drag active if pinch is close
                if length < 40:
                    cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0, 255, 0), cv2.FILLED)
                    
                    # If we haven't started dragging yet, press down
                    if not is_dragging:
                        pyautogui.mouseDown()
                        is_dragging = True
                        print("Dragging Started")
                
                else:
                    # If we were dragging and now opened fingers, release
                    if is_dragging:
                        pyautogui.mouseUp()
                        is_dragging = False
                        print("Dragging Stopped (Drop)")

            # 8. Frame Rate
            cTime = time.time()
            fps = 1 / (cTime - pTime) if (cTime - pTime) != 0 else 0
            pTime = cTime
            
            cv2.putText(img, f'FPS: {int(fps)}', (20, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)
            
            # 9. Display
            cv2.imshow("Jarvis Interface", img)
            if cv2.waitKey(1) == ord('q'):
                break

    except Exception as e:
        print(f"Error: {e}")
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
