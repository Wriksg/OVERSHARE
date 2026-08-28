import os
import sys
from PIL import Image
from ultralytics import YOLO
import pytesseract

tesseract_path = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
pytesseract.pytesseract.tesseract_cmd = tesseract_path

def run_sanity_check():
    print("--- Overshare Sanity Check ---")
    print("\n1. Testing Tesseract OCR...")
    if not os.path.exists(tesseract_path):
        print(f"❌ FAIL: Tesseract binary not found at {tesseract_path}")
        sys.exit(1)
    try:
        img = Image.new('RGB', (100, 30), color=(255, 255, 255))
        pytesseract.image_to_data(img)
        print("✅ PASS: Tesseract OCR is installed and operational.")
    except Exception as e:
        print(f"❌ FAIL: Tesseract failed. Error: {e}")

    print("\n2. Testing YOLOv8n Object Detection...")
    weights_dir = "weights"
    os.makedirs(weights_dir, exist_ok=True)
    weights_path = os.path.join(weights_dir, "yolov8n.pt")
    try:
        model = YOLO(weights_path)
        print(f"✅ PASS: YOLOv8n weights loaded successfully.")
        model.predict(source=img, device='cpu', verbose=False)
        print("✅ PASS: YOLOv8n CPU inference ran successfully.")
    except Exception as e:
        print(f"❌ FAIL: YOLOv8n failed. Error: {e}")

if __name__ == '__main__':
    run_sanity_check()
