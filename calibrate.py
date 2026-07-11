import cv2
import numpy as np

def empty(a):
    pass

def main():
    print("Initializing Camera...")
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    print("Creating Trackbars...")
    cv2.namedWindow("Trackbars")
    cv2.resizeWindow("Trackbars", 640, 240)
    
    cv2.createTrackbar("Hue Min", "Trackbars", 0, 179, empty)
    cv2.createTrackbar("Hue Max", "Trackbars", 20, 179, empty)
    cv2.createTrackbar("Sat Min", "Trackbars", 40, 255, empty)
    cv2.createTrackbar("Sat Max", "Trackbars", 255, 255, empty)
    cv2.createTrackbar("Val Min", "Trackbars", 70, 255, empty)
    cv2.createTrackbar("Val Max", "Trackbars", 255, 255, empty)

    # Force window to appear
    cv2.waitKey(1)

    print("Adjust these values until only your hand (skin) is white and everything else is black.")
    print("Then copy these values into hand_detector.py")
    
    while True:
        ret, img = cap.read()
        if not ret:
            print("Failed to read frame.")
            break
            
        img = cv2.flip(img, 1)
        imgHSV = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        
        try:
            h_min = cv2.getTrackbarPos("Hue Min", "Trackbars")
            h_max = cv2.getTrackbarPos("Hue Max", "Trackbars")
            s_min = cv2.getTrackbarPos("Sat Min", "Trackbars")
            s_max = cv2.getTrackbarPos("Sat Max", "Trackbars")
            v_min = cv2.getTrackbarPos("Val Min", "Trackbars")
            v_max = cv2.getTrackbarPos("Val Max", "Trackbars")
        except cv2.error:
            print("Window closed or error reading trackbar. Exiting.")
            break
        
        lower = np.array([h_min, s_min, v_min])
        upper = np.array([h_max, s_max, v_max])
        mask = cv2.inRange(imgHSV, lower, upper)
        
        # Display
        cv2.imshow("Original", img)
        cv2.imshow("Mask", mask)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
