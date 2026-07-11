import mediapipe as mp
try:
    print(f"mp.solutions: {mp.solutions}")
except AttributeError:
    print("AttributeError: mp.solutions not found")
    try:
        import mediapipe.python.solutions as solutions
        print(f"Found solutions at mediapipe.python.solutions: {solutions}")
    except ImportError:
        print("ImportError: mediapipe.python.solutions not found")

import importlib.util
print(f"mediapipe loc: {importlib.util.find_spec('mediapipe').origin}")
