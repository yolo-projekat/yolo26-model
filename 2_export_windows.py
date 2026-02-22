from ultralytics import YOLO

def export_windows():
    print("Compiling Windows Target (ONNX)...")
    model = YOLO("yolo26n.pt") 
    
    # dynamic=True handles variable window/image scaling
    model.export(
        format="onnx", 
        imgsz=640, 
        dynamic=True,  
        simplify=True, 
        opset=17 
    )
    print("\n[SUCCESS] Windows ONNX export complete.")

if __name__ == "__main__":
    export_windows()