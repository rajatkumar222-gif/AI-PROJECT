import sys
print(f"Python Version: {sys.version}")

try:
    import mediapipe.python._framework_bindings as fb
    print("Import _framework_bindings success")
except ImportError as e:
    print(f"Import _framework_bindings failed: {e}")

try:
    import _framework_bindings
    print("Import _framework_bindings (direct) success")
except ImportError:
    pass
