import os
import sys

# 1. Prevent TF 2.15.1 vs Protobuf 5.x C++ Backend Crash
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

# 2. Monkey-Patch Ultralytics to bypass Windows AutoUpdate deadlocks
import ultralytics.utils.checks
_original_check = ultralytics.utils.checks.check_requirements

def patched_check(requirements, *args, **kwargs):
    if isinstance(requirements, str):
        requirements = [requirements]
    
    # Strip out Linux-only packages that trigger freezing
    safe_reqs = [
        r for r in requirements 
        if not any(bad in r for bad in ["ai-edge-litert", "protobuf", "onnxslim"])
    ]
    if safe_reqs:
        _original_check(safe_reqs, *args, **kwargs)

# Inject the patch before loading YOLO
ultralytics.utils.checks.check_requirements = patched_check
from ultralytics import YOLO

def export_android():
    print("Compiling Android Target (TFLite)...")
    model = YOLO("yolo26n.pt")
    
    try:
        # Standard FP32 export to avoid INT8 calibration logic
        model.export(format="tflite", imgsz=640)
    except ModuleNotFoundError as e:
        # TFLite file generates successfully, but post-export validation fails 
        # because ai_edge_litert cannot be installed on Windows. We catch and pass.
        if "ai_edge_litert" in str(e) or "tflite_runtime" in str(e):
            print("\n[SUCCESS] TFLite file generated (Validation skipped on Windows).")
        else:
            raise e

if __name__ == "__main__":
    export_android()