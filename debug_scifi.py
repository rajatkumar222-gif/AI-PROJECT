import sys
print(f"Python: {sys.version}")
print(f"Executable: {sys.executable}")

try:
    import mediapipe as mp
    print(f"MediaPipe: {mp.__file__}")
    print(f"Dir(mp): {dir(mp)}")
    
    try:
        print(f"mp.solutions: {mp.solutions}")
    except AttributeError:
        print("mp.solutions MISSING")

    try:
        import mediapipe.python
        print("import mediapipe.python SUCCESS")
    except ImportError as e:
        print(f"import mediapipe.python FAILED: {e}")

except ImportError as e:
    print(f"MediaPipe Import FAILED: {e}")
