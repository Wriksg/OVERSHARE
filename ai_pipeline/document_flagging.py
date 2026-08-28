import re
import sys
from .ocr import run_ocr
from .detection import detect_objects

# Regex for ID-like sequences
DOCUMENT_PATTERNS = [
    r'\b\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}\b',  # Credit card
    r'\b\d{3}-\d{2}-\d{4}\b',                    # SSN
    r'\b[A-Z0-9]{9,15}\b',                       # Passport/ID
    r'\b\d{7,}\b'                                # Generic long number
]
TARGET_CLASSES = {"book", "laptop", "cell phone", "tv", "person"}

def check_overlap(box1, box2):
    x1, y1, w1, h1 = box1
    x2, y2, w2, h2 = box2
    l1, t1, r1, b1 = x1, y1, x1 + w1, y1 + h1
    l2, t2, r2, b2 = x2, y2, x2 + w2, y2 + h2
    return not (r1 < l2 or l1 > r2 or b1 < t2 or t1 > b2)

def detect_document_exposure(ocr_results, yolo_results):
    flags = []
    for obj in yolo_results:
        if obj["class"] not in TARGET_CLASSES: continue
        for text_region in ocr_results:
            if check_overlap(text_region["bbox"], obj["bbox"]):
                text = text_region["text"]
                for pattern in DOCUMENT_PATTERNS:
                    if re.search(pattern, text):
                        flags.append({
                            "type": "document_exposure",
                            "object_class": obj["class"],
                            "bbox": text_region["bbox"],
                            "matched_text": text
                        })
                        break
    return flags

if __name__ == '__main__':
    test_image = sys.argv[1] if len(sys.argv) > 1 else "test.jpg"
    print(f"Running pipeline on {test_image}...\n")
    ocr_res = run_ocr(test_image)
    yolo_res = detect_objects(test_image)
    flags = detect_document_exposure(ocr_res, yolo_res)
    print("--- Flags Detected ---")
    if not flags:
        print("No document exposure flags detected.")
    for f in flags:
        print(f)
