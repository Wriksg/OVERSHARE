# Overshare

A fully local, on-device photo privacy scanner. Overshare scans a photo before you post it — catching GPS metadata, exposed background text/documents, and (stretch goal) unrecognized faces — and shows you how to fix it in one tap. No cloud calls, no uploads, nothing leaves the machine.

Built for a hackathon in ~24 hours by a 2-person team.

---

## Team

| Track | Owner |
|---|---|
| AI/ML + Frontend | Wrik |
| Backend (Go) + IPFS/Anvil + Curated demo set | Ayana |

---

## Architecture

```
[ai_pipeline/*.py — OCR, YOLO, document-exposure logic, template-based explanations]
        │
        ▼  wrapped by ai_service/main.py (FastAPI, local, :8001)
[HTTP over localhost — only used for the bonus live scan; judged demo reads precomputed_scans.json]
        │
        ▼
[Go backend, :8080] ──(local Kubo node)──> IPFS
                     ──(local Anvil chain)──> smart contract
        │
        ▼  REST: /api/scan, /api/fix, /api/certify
[React frontend]
```

Everything runs locally. No API keys, no external network calls, no rate limits.

---

## Status

**AI/ML — 8/10 steps complete**

- [x] Environment setup (Tesseract, YOLOv8n, cached weights)
- [x] OCR module (`ai_pipeline/ocr.py`)
- [x] Object detection (`ai_pipeline/detection.py`)
- [x] Document-exposure logic (`ai_pipeline/document_flagging.py`)
- [x] Template-based explanation engine — no LLM (`ai_pipeline/reasoning.py`)
- [x] AI microservice wrapper (`ai_service/main.py`)
- [x] Precomputed scan cache (`ai_pipeline/build_cache.py` → `demo-assets/precomputed_scans.json`) — **currently empty; waiting on real curated images from Ayana**
- [x] Benchmark suite (`ai_pipeline/benchmark/`)
- [ ] Integration testing with the Go backend — blocked on backend being live
- [ ] Face match (stretch goal) — not started, gated until core loop is demo-ready

**Frontend — 3/10 steps complete**

- [x] Project scaffold (React + Vite + Tailwind v4)
- [x] API client with mocked responses (`frontend/src/api/overshareApi.js`)
- [x] Upload screen
- [ ] Results screen — in progress
- [ ] Everything else — not started

**Known open items**
- EXIF/GPS metadata extraction is not yet implemented anywhere in the pipeline. Ownership (Python vs. Go) needs confirming with Ayana.
- `demo-assets/*.jpg` are placeholders. Real curated 5-image set is Ayana's responsibility (Fix 3).

---

## AI Service — HTTP Contract

Frozen Day 1, shared with the Go backend. Base URL: `http://localhost:8001`

| Route | Method | Returns |
|---|---|---|
| `/health` | GET | `{"status": "ok"}` |
| `/ocr` | POST | `list[TextRegion]` |
| `/detect` | POST | `list[DetectedObject]` |
| `/document-flags` | POST | `list[DocumentFlag]` |
| `/explain` | POST | `string` (instant — template lookup, not a model call) |
| `/face-match` | POST | `bool` (stretch goal, not yet implemented) |

```python
TextRegion     = {"text": str, "bbox": [x, y, w, h], "confidence": float}
DetectedObject = {"class": str, "bbox": [x, y, w, h], "confidence": float}
DocumentFlag   = {"type": "document_exposure", "object_class": str, "bbox": [x, y, w, h], "matched_text": str}
```

The judged demo never calls this service live — it reads `demo-assets/precomputed_scans.json` directly. The service only matters for the bonus live-scan path.

---

## Setup

### Requirements
- Python 3.12+ (avoid the Microsoft Store distribution on Windows — it causes path-length build failures with `torch`/`ultralytics`)
- Node.js + npm
- Tesseract OCR binary

### AI/ML
```bash
# System dependency
sudo apt install -y tesseract-ocr        # Linux/WSL
# Windows: install Tesseract separately, add to PATH

# Python environment
python -m venv venv
venv\Scripts\activate                     # Windows
source venv/bin/activate                  # macOS/Linux
pip install --upgrade pip
pip install -r requirements.txt
```

Sanity check before touching anything else:
```bash
python windows_sanity_check.py
```

Run the AI microservice:
```bash
python -m uvicorn ai_service.main:app --reload --port 8001
```

Run the benchmark suite:
```bash
python ai_pipeline/benchmark/run_benchmark.py
```

Rebuild the precomputed demo cache:
```bash
python -m ai_pipeline.build_cache
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```
Runs at `http://localhost:5173`.

---

## Project Structure

```
OVERSHARE/
├── ai_pipeline/
│   ├── ocr.py                  # Tesseract wrapper
│   ├── detection.py             # YOLOv8n wrapper
│   ├── document_flagging.py     # OCR + YOLO overlap logic (Fix 2)
│   ├── reasoning.py              # Template-based explanations, no LLM
│   ├── build_cache.py            # Precomputes demo-assets/precomputed_scans.json
│   └── benchmark/
│       ├── run_benchmark.py
│       └── benchmark_results.md
├── ai_service/
│   └── main.py                  # FastAPI wrapper exposing the pipeline over HTTP
├── demo-assets/
│   ├── demo_1.jpg … demo_5.jpg   # Curated demo images (placeholders — pending)
│   └── precomputed_scans.json    # Cached full pipeline output per image
├── frontend/
│   └── src/
│       ├── api/overshareApi.js   # API client (mocked until backend is live)
│       └── ...screens/components
├── requirements.txt
└── README.md
```

---

## Design Decisions Worth Knowing

- **No LLM.** Explanations are generated by a deterministic template engine (`reasoning.py`), not a model call. Removes model-loading latency, an install dependency (Ollama), and hallucination risk — at the cost of less varied phrasing, which is an acceptable trade for a hackathon demo.
- **No cloud, ever.** OCR (Tesseract) and detection (YOLOv8n) both run fully offline, on CPU.
- **Precomputed cache, not live inference, for the judged demo.** OCR + YOLO together take ~0.5–2s per image — fine for a background scan, too risky to call live on stage. The 5 curated images are precomputed ahead of time.
- **Face matching is a stretch goal**, explicitly gated until the core Upload → Scan → Fix loop is fully demo-ready. It does not block the pitch if it doesn't ship.

---

## License

Hackathon project — no license specified.
