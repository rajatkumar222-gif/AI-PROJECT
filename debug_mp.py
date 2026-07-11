import mediapipe as mp
import os

print(f"MediaPipe path: {mp.__file__}")
print(f"Dir(mp): {dir(mp)}")
try:
    import mediapipe.python.solutions as solutions
    print("Direct import of solutions successful")
except ImportError as e:
    print(f"Direct import of solutions failed: {e}")
try:
    print(f"mp.solutions: {mp.solutions}")
except AttributeError:
    print("mp.solutions does not exist")
