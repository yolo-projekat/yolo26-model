import os
from ultralytics import YOLO

def download_and_verify():
    model_name = "yolo26n.pt"
    print(f"Initializing {model_name}...")
    
    # Loads model and triggers download if missing
    model = YOLO(model_name)
    
    if os.path.exists(model_name):
        print(f"\n[SUCCESS] '{model_name}' saved to: {os.getcwd()}")
    else:
        print("\n[ERROR] Model file not found.")
        return

    print("Running verification inference...")
    results = model("https://ultralytics.com/images/bus.jpg")
    
    for result in results:
        result.show() 

if __name__ == "__main__":
    download_and_verify()