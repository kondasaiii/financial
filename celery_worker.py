from celery import Celery
from tools import FinancialDocumentTool
from database import SessionLocal, AnalysisResult
import os

celery = Celery(
    "worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

@celery.task
def process_document(file_path, filename, query):
    # Read and analyze file deterministically
    text = FinancialDocumentTool.read_data_tool(file_path)
    analysis = FinancialDocumentTool.analyze_financial_text(text)

    # Save result to DB
    db = SessionLocal()
    record = AnalysisResult(
        filename=filename,
        query=query,
        result=analysis
    )
    db.add(record)
    db.commit()
    db.close()

    # Remove uploaded file
    if os.path.exists(file_path):
        os.remove(file_path)

    return analysis