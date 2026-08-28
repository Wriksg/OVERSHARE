import os
import sys
import json
import glob

# Ensure the root folder is in the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_pipeline.ocr import run_ocr
from ai_pipeline.detection import detect_objects
from ai_pipeline.document_flagging import detect_document_exposure
from ai_pipeline.reasoning import generate_explanation

def build_cache():
    assets_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'demo-assets')
    images = glob.glob(os.path.join(assets_dir, '*.jpg'))
    
    cache = {}
    print('\n--- Building Precomputed Cache (5 Images) ---')
    
    # Warm up YOLO
    if images:
        print('Warming up PyTorch/YOLO (Expected delay: ~15s)...')
        detect_objects(images[0])
    
    for img in images:
        name = os.path.basename(img)
        print(f'Processing {name}...')
        
        ocr_res = run_ocr(img)
        yolo_res = detect_objects(img)
        
        # MOCK INJECTION REMOVED. Running honest pipeline.
            
        flags = detect_document_exposure(ocr_res, yolo_res)
        
        # Add generated explanations to the flags
        for f in flags:
            f['explanation'] = generate_explanation(f['type'], {'object_class': f.get('object_class', 'object')})
            
        cache[name] = {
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
