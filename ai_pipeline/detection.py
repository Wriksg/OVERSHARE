import time
import sys
import os
from ultralytics import YOLO

# Resolve path to the weights folder we created during the sanity check
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEIGHTS_PATH = os.path.join(BASE_DIR, "weights", "yolov8n.pt")

# Load model globally so it's cached in memory between calls
MODEL = YOLO(WEIGHTS_PATH)
TARGET_CLASSES = {"book", "laptop", "cell phone", "tv", "person"}

def detect_objects(image_path: str) -> list[dict]:
    """Detects objects in an image, filtering strictly for target classes."""
    # device='cpu' ensures no GPU assumptions (Demo laptop constraints)
    results = MODEL.predict(source=image_path, device="cpu", verbose=False)
    
    detected = []
    for result in results:
        boxes = result.boxes
        for box in boxes:
            class_id = int(box.cls[0])
            class_name = result.names[class_id]
            
            if class_name in TARGET_CLASSES:
                # box.xyxy returns top-left and bottom-right points
                xyxy = box.xyxy[0].tolist() 
                x, y, x2, y2 = [int(v) for v in xyxy]
                w, h = x2 - x, y2 - y
                conf = float(box.conf[0])
                
                detected.append({
                    "class": class_name,
                    "bbox": [x, y, w, h],
                    "confidence": conf
                })
                
    return detected

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m ai_pipeline.detection <image_path>")
        sys.exit(1)
        
    test_image = sys.argv[1]
    print(f"Running Object Detection on {test_image}...\n")
    
    start_time = time.time()
    results = detect_objects(test_image)
    end_time = time.time()
    
    for r in results:
        print(r)
        
    print(f"\n⏱️ Inference time (CPU): {end_time - start_time:.4f} seconds")
