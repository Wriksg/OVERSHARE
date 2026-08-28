import os
import sys
import json
import glob
import hashlib

# Ensure the root folder is in the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_pipeline.ocr import run_ocr
from ai_pipeline.detection import detect_objects
from ai_pipeline.document_flagging import detect_document_exposure
from ai_pipeline.reasoning import generate_explanation

def get_file_hash(filepath):
    """Computes the SHA-256 hash of a file's binary contents."""
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        # Read in chunks to handle large files efficiently
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def build_cache():
    assets_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'demo-assets')
    images = glob.glob(os.path.join(assets_dir, '*.jpg'))
    
    cache = {}
    print('\n--- Building Precomputed Cache (SHA-256 Keys) ---')
    
    # Warm up YOLO to absorb the PyTorch cold start delay (~15s)
    if images:
        print('Warming up PyTorch/YOLO...')
        detect_objects(images[0])
    
    print('\n--- Image SHA-256 Hashes ---')
    for img in images:
        name = os.path.basename(img)
        img_hash = get_file_hash(img)
        
        # Verify and print the 64-char hash
        print(f"{name} -> {img_hash} (Length: {len(img_hash)})")
        
        # Run honest pipeline (No mock data)
        ocr_res = run_ocr(img)
        yolo_res = detect_objects(img)
        flags = detect_document_exposure(ocr_res, yolo_res)
        
        # Generate explanations for any flags found
        for f in flags:
            f['explanation'] = generate_explanation(f['type'], {'object_class': f.get('object_class', 'object')})
            
        # Store in cache keyed strictly by the 64-char hex digest
        cache[img_hash] = {
            'ocr_results': ocr_res,
            'yolo_results': yolo_res,
            'flags': flags
        }
        
    out_path = os.path.join(assets_dir, 'precomputed_scans.json')
    with open(out_path, 'w') as f:
        json.dump(cache, f, indent=2)
        
    print('\n================ PRECOMPUTED_SCANS.JSON (HONEST STATE) ================')
    print(json.dumps(cache, indent=2))
    print('=======================================================================')

if __name__ == '__main__':
    build_cache()
