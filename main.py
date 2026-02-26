from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
from celery_worker import process_document
from database import SessionLocal, AnalysisResult

app = FastAPI(title="Financial Document Analyzer")

@app.get("/")
def root():
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    file_id = str(uuid.uuid4())
    os.makedirs("data", exist_ok=True)
    file_path = f"data/{file_id}.pdf"

    try:
        with open(file_path, "wb") as f:
            f.write(await file.read())

        task = process_document.delay(file_path, file.filename, query)

        return {
            "status": "processing",
            "task_id": task.id
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history():
    db = SessionLocal()
    results = db.query(AnalysisResult).all()
    db.close()

    return [
        {
            "id": r.id,
            "filename": r.filename,
            "query": r.query,
            "result": r.result,
            "created_at": r.created_at
        }
        for r in results
    ]