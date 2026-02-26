# Financial Document Analyzer - Debug Assignment

## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents.

## Getting Started

### Install Required Libraries
```sh
pip install -r requirement.txt
```

### Sample Document
The system analyzes financial documents like Tesla's Q2 2025 financial update.

**To add Tesla's financial document:**
1. Download the Tesla Q2 2025 update from: https://www.tesla.com/sites/default/files/downloads/TSLA-Q2-2025-Update.pdf
2. Save it as `data/sample.pdf` in the project directory
3. Or upload any financial PDF through the API endpoint

**Note:** Current `data/sample.pdf` is a placeholder - replace with actual Tesla financial document for proper testing.

# You're All Not Set!
🐛 **Debug Mode Activated!** The project has bugs waiting to be squashed - your mission is to fix them and bring it to life.

## Debugging Instructions

1. **Identify the Bug**: Carefully read the code in each file and understand the expected behavior. There is a bug in each line of code. So be careful.
2. **Fix the Bug**: Implement the necessary changes to fix the bug.
3. **Test the Fix**: Run the project and verify that the bug is resolved.
4. **Repeat**: Continue this process until all bugs are fixed.

## Expected Features
- Upload financial documents (PDF format)
- AI-powered financial analysis
- Investment recommendations
- Risk assessment
- Market insights

Instructions to run the project:

Financial Document Analyzer
Run Instructions (From Scratch)

1. Open terminal inside the project folder.

2. Create virtual environment:

   python -m venv venv

3. Activate virtual environment (Windows):

   venv\Scripts\activate

4. Update pip:

   python -m pip install --upgrade pip

5. Install dependencies:

   pip install -r requirements.txt

   If needed:
   pip install crewai celery redis

6. Start Redis:

   If using Docker:
   docker run -d -p 6379:6379 redis

   OR if Redis is installed locally:
   redis-server

7. Start Celery Worker:

   python -m celery -A celery_worker.celery worker --pool=solo --loglevel=info

   Leave this terminal open.

8. Start FastAPI Server (open new terminal):

   Activate venv again:
   venv\Scripts\activate

   Run:
   uvicorn main:app --reload

9. Open browser and go to:

   http://127.0.0.1:8000/docs

10. Test the API:

   - Use POST /analyze
   - Upload a PDF file
   - Click Execute

11. Check stored results:

   - Use GET /history

If all steps run without errors, the application is working successfully.
