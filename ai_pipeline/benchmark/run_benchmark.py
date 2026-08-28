import time
import os
import sys
import glob

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ai_pipeline.ocr import run_ocr
from ai_pipeline.detection import detect_objects

def run_benchmark():
    img_dir = os.path.join(os.path.dirname(__file__), 'test_images')
    images = glob.glob(os.path.join(img_dir, '*.jpg'))
    
    results = []
    print('--- Starting Benchmark (8 Images) ---')
    for img in images:
        name = os.path.basename(img)
        print(f'Benchmarking {name}...')
        
        t0 = time.time()
        run_ocr(img)
        t_ocr = time.time() - t0
        
        t0 = time.time()
        detect_objects(img)
        t_yolo = time.time() - t0
        
        results.append((name, t_ocr, t_yolo, t_ocr + t_yolo))
        
    md_path = os.path.join(os.path.dirname(__file__), 'benchmark_results.md')
    with open(md_path, 'w') as f:
        f.write('# Overshare AI Benchmark Results\n\n')
        f.write('| Image | OCR Time (s) | YOLO Time (s) | Total Time (s) |\n')
        f.write('|---|---|---|---|\n')
        for r in results:
            f.write(f'| {r[0]} | {r[1]:.4f} | {r[2]:.4f} | {r[3]:.4f} |\n')
            
    print('\n================ BENCHMARK RESULTS.MD ================')
    with open(md_path, 'r') as f:
        print(f.read())
    print('======================================================')

if __name__ == '__main__':
    run_benchmark()
