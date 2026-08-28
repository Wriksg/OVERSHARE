import os
import sys
import json
import glob

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from ai_pipeline.ocr import run_ocr
from ai_pipeline.detection import detect_objects
from ai_pipeline.document_flagging import detect_document_exposure
from ai_pipeline.reasoning import generate_explanation

def build_cache():
    assets_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'demo-assets')
    images = glob.glob(os.path.join(assets_dir, '*.jpg'))
    
    cache = {}
    print('\n--- Building Precomputed Cache (5 Images) ---')
    for img in images:
        name = os.path.basename(img)
        print(f'Processing {name}...')
        ocr_res = run_ocr(img)
        yolo_res = detect_objects(img)
        
        # Inject mock d
cd C:\Users\wriks\OVERSHARE
.\venv\Scripts\Activate.ps1

@"
import os
from PIL import Image, ImageDraw

os.makedirs('ai_pipeline/benchmark/test_images', exist_ok=True)
os.makedirs('demo-assets', exist_ok=True)

for i in range(1, 9):
    img = Image.new('RGB', (300, 300), color=(200, 200, 200))
    d = ImageDraw.Draw(img)
    d.text((10, 10), f'Benchmark {i}', fill=(0,0,0))
    img.save(f'ai_pipeline/benchmark/test_images/bench_{i}.jpg')

for i in range(1, 6):
    img = Image.new('RGB', (500, 500), color=(255, 255, 255))
    img.save(f'demo-assets/demo_{i}.jpg')

print('✅ Test images generated successfully.')
