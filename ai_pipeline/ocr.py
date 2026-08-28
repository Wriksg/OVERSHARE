import pytesseract
from PIL import Image
import sys

# Explicitly set Tesseract path for Windows
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def run_ocr(image_path: str) -> list[dict]:
    """Runs OCR on an image and returns word-level bounding boxes and text."""
    try:
        img = Image.open(image_path)
    except Exception as e:
        print(f"Error loading image {image_path}: {e}")
        return []

    # output_type=pytesseract.Output.DICT gives us a clean dictionary of arrays
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
    results = []

    for i in range(len(data['text'])):
        text = data['text'][i].strip()
        conf = float(data['conf'][i])
        
        # Filter out empty text and low-confidence/block-level artifacts (conf == -1)
        if text and conf > 0:
            x = data['left'][i]
            y = data['top'][i]
            w = data['width'][i]
            h = data['height'][i]
            
            results.append({
                "text": text,
                "bbox": [x, y, w, h],
                "confidence": conf
            })
            
    return results

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m ai_pipeline.ocr <image_path>")
        sys.exit(1)
        
    test_image = sys.argv[1]
    print(f"Running OCR on {test_image}...\n")
    results = run_ocr(test_image)
    
    for r in results:
        print(r)
