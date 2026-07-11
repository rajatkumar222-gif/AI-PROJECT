import cv2

class Camera:
    def __init__(self, camera_index=0, width=640, height=480):
        self.cap = cv2.VideoCapture(camera_index)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        
        if not self.cap.isOpened():
            raise Exception(f"Could not open video device {camera_index}")

    def read(self):
        ret, frame = self.cap.read()
        if not ret:
            return None
        # Flip frame horizontally for a mirror effect, which is more intuitive for gesture control
        return cv2.flip(frame, 1)

    def release(self):
        self.cap.release()
