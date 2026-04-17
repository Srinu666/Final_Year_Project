"""FastAPI backend for the Document Summarizer.

Endpoints:
  POST /summarize          - Summarize pasted text
  POST /summarize_file     - Summarize an uploaded file (.txt, .pdf, .docx)
  POST /api/summarize      - Alias for /summarize
  POST /api/summarize_file - Alias for /summarize_file
  GET  /api/health         - Health check
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
import sys
import os
import traceback


# ── Request Model ─────────────────────────────────────────────────────────────

class TextIn(BaseModel):
    text: str


# ── App Initialization ───────────────────────────────────────────────────────

app = FastAPI(title="Document Summarizer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -- Ensure run_model.py is importable from any working directory -----------
_BACKEND_DIR = Path(__file__).resolve().parent          # .../project/backend
_UTILS_DIR   = _BACKEND_DIR / 'utils'                  # .../project/backend/utils
_PROJECT_DIR = _BACKEND_DIR.parent                      # .../project
_ROOT_DIR    = _PROJECT_DIR.parent                      # .../KIEK_CSM_TEAM-6

for _p in [str(_ROOT_DIR), str(_UTILS_DIR), str(_PROJECT_DIR), str(_BACKEND_DIR)]:
    if _p not in sys.path:
        sys.path.insert(0, _p)

print(f"[app] Root: {_ROOT_DIR}")
print(f"[app] run_model at root: {(_ROOT_DIR / 'run_model.py').exists()}")
print(f"[app] run_model in utils: {(_UTILS_DIR / 'run_model.py').exists()}")

try:
    from run_model import make_summarizer
    summarize_func, _ = make_summarizer()
    print("[app] OK: Summarizer loaded successfully")
except Exception as e:
    print(f"[app] FAIL: Could not load run_model: {e}")
    traceback.print_exc()

    def summarize_func(text):
        return "Error: Could not load model. Please check server logs."


# ── Wrapper with Error Handling ──────────────────────────────────────────────

def summarize(text: str) -> str:
    """Run summarization with error classification."""
    result = summarize_func(text)

    if isinstance(result, str):
        if result.startswith("Input too small"):
            raise ValueError(result)
        elif result.startswith(("Internal Model Error:", "System Error", "Error:")):
            raise Exception(result)

    return result


# ── Constants ────────────────────────────────────────────────────────────────

MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB
ALLOWED_EXTENSIONS = {"txt", "docx", "pdf"}


# ── File Upload Endpoint ────────────────────────────────────────────────────

@app.post("/summarize_file")
async def summarize_file_endpoint(file: UploadFile = File(...)):
    """Summarize an uploaded document file."""
    filename = file.filename or ""
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=415, detail=f"Unsupported file type: .{ext}")

    tmp_path = None
    try:
        import tempfile

        # Import file readers
        try:
            from project.backend.utils.read_docx import read_file as read_docx_file
            from project.backend.utils.read_pdf import read_file as read_pdf_file
        except ImportError:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            try:
                from utils.read_docx import read_file as read_docx_file
                from utils.read_pdf import read_file as read_pdf_file
            except ImportError as ie:
                raise HTTPException(
                    status_code=500, detail=f"Failed to import file readers: {ie}"
                )

        # Write upload to temp file
        contents = await file.read()
        if len(contents) > MAX_FILE_SIZE_BYTES:
            raise HTTPException(status_code=413, detail="File too large (max 10 MB)")

        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{ext}") as tmp:
            tmp.write(contents)
            tmp_path = tmp.name

        # Extract text based on file type
        if ext == "docx":
            text = read_docx_file(tmp_path)
        elif ext == "pdf":
            text = read_pdf_file(tmp_path)
        else:
            with open(tmp_path, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()

        if not text or not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the uploaded file. Please try a different file.",
            )

        word_count = len(text.split())
        if word_count < 100:
            raise HTTPException(
                status_code=400,
                detail=f"File is too small ({word_count} words). Minimum 100 words required.",
            )

        try:
            result = summarize(text)
            return {"summary": result}
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))

    except HTTPException:
        raise
    except Exception as e:
        print(f"Error in summarize_file_endpoint: {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Server error: {e}")
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.unlink(tmp_path)
            except Exception:
                pass


# ── Text Summarization Endpoint ──────────────────────────────────────────────

@app.post("/summarize")
async def summarize_endpoint(payload: TextIn):
    """Summarize pasted text."""
    text = (payload.text or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="Empty text provided")

    try:
        result = summarize(text)
        return {"summary": result}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        print(f"Error in summarize_endpoint: {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Server error: {e}")


# ── API Aliases ──────────────────────────────────────────────────────────────

@app.post("/api/summarize")
async def summarize_api(payload: TextIn):
    """Alias for /summarize."""
    return await summarize_endpoint(payload)


@app.post("/api/summarize_file")
async def summarize_file_api(file: UploadFile = File(...)):
    """Alias for /summarize_file."""
    return await summarize_file_endpoint(file)


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}
