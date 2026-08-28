import os
import shutil
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from ai_pipeline.ocr import run_ocr
from ai_pipeline.detection import detect_objects
from ai_pipeline.document_flagging import detect_document_exposure
from ai_pipeline.reasoning import generate_explanation

app = FastAPI()

class DocFlagReq(BaseModel):
    ocr_results: list
    yolo_results: list

class ExplainReq(BaseModel):
    flag_type: str
    context: dict

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ocr")
def ocr_route(file: UploadFile = File(...)):
    path = f"temp_{file.filename}"
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    results = run_ocr(path)
    os.remove(path)
    return {"ocr_results": results}

@app.post("/detect")
def detect_route(file: UploadFile = File(...)):
    path = f"temp_{file.filename}"
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    results = detect_objects(path)
    os.remove(path)
    return {"yolo_results": results}

@app.post("/document-flags")
def flags_route(req: DocFlagReq):
    flags = detect_document_exposure(req.ocr_results, req.yolo_results)
    return {"flags": flags}

@app.post("/explain")
def explain_route(req: ExplainReq):
    explanation = generate_explanation(req.flag_type, req.context)
    return {"explanation": explanation}
