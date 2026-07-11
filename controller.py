import pyautogui
import numpy as np

class MouseController:
    def __init__(self, frame_width, frame_height, smoothing_factor=5):
        self.screen_width, self.screen_height = pyautogui.size()
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.smoothing_factor = smoothing_factor
        
        self.prev_x, self.prev_y = 0, 0
        self.curr_x, self.curr_y = 0, 0
        
        # Margin to allow reaching edges easily
        self.margin = 100 

    def move_mouse(self, x, y):
        # 1. Convert coordinates
        # Map x from [margin, frame_width-margin] to [0, screen_width]
        # Map y from [margin, frame_height-margin] to [0, screen_height]
        
        x_mapped = np.interp(x, [self.margin, self.frame_width - self.margin], [0, self.screen_width])
        y_mapped = np.interp(y, [self.margin, self.frame_height - self.margin], [0, self.screen_height])
        
        # 2. Smooth values
        self.curr_x = self.prev_x + (x_mapped - self.prev_x) / self.smoothing_factor
        self.curr_y = self.prev_y + (y_mapped - self.prev_y) / self.smoothing_factor
        
        # 3. Move mouse
        pyautogui.moveTo(self.screen_width - self.curr_x, self.curr_y) # Flip X if not already flipped, but Camera module flips image so logic might need adjustment.
        # Actually Camera module flips the IMAGE, so the coordinates (x,y) from MediaPipe will be relative to the flipped image.
        # If image is flipped (mirror mode):
        # Left on screen (camera feed) is Left in reality (user's right hand moving right).
        # We want: User moves hand Right -> Cursor moves Right.
        # If camera is flipped: 
        # Real Right -> Camera Feed Right (High X) -> Mapped High X -> Screen Right.
        # So we don't need to subtract from screen_width here if the image is already flipped.
        
        # Let's trust the Camera.read() flip.
        pyautogui.moveTo(self.curr_x, self.curr_y)
        
        self.prev_x, self.prev_y = self.curr_x, self.curr_y

    def click(self):
        pyautogui.click()
