# Project Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                        │
│                     (Web Browser / CLI)                      │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                         FRONTEND                             │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │ index.html │  │ script.js  │  │ style.css  │            │
│  └────────────┘  └────────────┘  └────────────┘            │
│         │                │                │                  │
│         └────────────────┴────────────────┘                  │
│                          │                                   │
│                   HTTP POST Request                          │
│              (localhost:3000 → localhost:8000)               │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                      BACKEND API                             │
│                      (FastAPI)                               │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  app.py - Main API Server                           │   │
│  │  ├─ POST /api/summarize       (text input)          │   │
│  │  ├─ POST /api/summarize_file  (file upload)         │   │
│  │  └─ GET  /api/health          (health check)        │   │
│  └──────────────────────────────────────────────────────┘   │
│                          │                                   │
│                          ▼                                   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Utils Layer                                         │   │
│  │  ├─ read_docx.py  (DOCX file parsing)              │   │
│  │  ├─ read_pdf.py   (PDF file parsing)               │   │
│  │  └─ summarize.py  (Text processing)                │   │
│  └──────────────────────────────────────────────────────┘   │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   SUMMARIZATION ENGINE                       │
│                     (run_model.py)                           │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Pipeline:                                           │   │
│  │  1. Validation (min 100 words)                      │   │
│  │  2. Chunking (120-word segments)                    │   │
│  │  3. T5 Model Processing                             │   │
│  │  4. Deduplication                                   │   │
│  │  5. Title Generation                                │   │
│  │  6. Bullet-Point Formatting                         │   │
│  └──────────────────────────────────────────────────────┘   │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                      T5 MODEL                                │
│                   (Hugging Face)                             │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Model: t5-base                                      │   │
│  │  Parameters: ~220M                                   │   │
│  │  Architecture: Encoder-Decoder Transformer           │   │
│  │  Task: Abstractive Summarization                     │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. File Upload Flow
```
User uploads file (TXT/DOCX/PDF)
    ↓
Frontend validates file type & size
    ↓
FormData sent to /api/summarize_file
    ↓
Backend extracts text using utils
    ↓
Word count validation (≥100 words)
    ↓
Text sent to summarization engine
    ↓
T5 model generates summary
    ↓
Formatted response returned to frontend
    ↓
Display summary with stats
```

### 2. Text Input Flow
```
User pastes text
    ↓
Frontend counts words (client-side)
    ↓
JSON payload sent to /api/summarize
    ↓
Backend validates text
    ↓
Text sent to summarization engine
    ↓
T5 model generates summary
    ↓
Response with summary + compression stats
    ↓
Display in output card
```

## Component Connections

### Frontend ↔ Backend
- **Protocol**: HTTP/REST
- **Format**: JSON (text) / FormData (files)
- **Ports**: 3000 (frontend) → 8000 (backend)
- **CORS**: Enabled for local development

### Backend ↔ Model
- **Interface**: Python function calls
- **Module**: `run_model.make_summarizer()`
- **Input**: Raw text string
- **Output**: Formatted summary string

### Model ↔ Transformers
- **Library**: Hugging Face Transformers
- **Pipeline**: `pipeline("summarization", model="t5-base")`
- **Tokenizer**: T5Tokenizer
- **Device**: CPU (GPU optional)

## File Dependencies

```
app.py
├── imports run_model.make_summarizer()
├── imports backend.utils.read_docx
├── imports backend.utils.read_pdf
└── uses FastAPI framework

run_model.py
├── imports transformers (T5)
├── defines summarization pipeline
└── standalone CLI interface

frontend/script.js
├── calls API_URL (localhost:8000/api/summarize)
├── calls FILE_API_URL (localhost:8000/api/summarize_file)
└── handles UI interactions

frontend/index.html
├── includes script.js
├── includes style.css
└── defines UI structure
```

## Error Handling Flow

```
User Input
    ↓
Frontend Validation
    ├─ File too large → Show error
    ├─ Wrong file type → Show error
    └─ Pass → Send to backend
         ↓
Backend Validation
    ├─ Text too short → HTTP 400 + message
    ├─ File read error → HTTP 400
    ├─ Server error → HTTP 500
    └─ Pass → Process
         ↓
Model Processing
    ├─ Validation error → Return error string
    ├─ Model error → Return fallback message
    └─ Success → Return summary
         ↓
Frontend Display
    ├─ Error → showError() with message
    └─ Success → Display summary + stats
```

## Technology Stack

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling (modern, responsive)
- **Vanilla JavaScript**: Logic (no frameworks)
- **Server**: Python http.server

### Backend
- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation
- **Python 3.8+**: Runtime

### AI/ML
- **Transformers**: Hugging Face library
- **PyTorch**: Deep learning backend
- **T5**: Google's text-to-text model
- **SentencePiece**: Tokenization

### File Processing
- **python-docx**: DOCX reading
- **PyPDF2/pdfplumber**: PDF reading
- **tempfile**: Temporary file handling

## Configuration Points

### Backend (app.py)
```python
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB
MIN_WORD_COUNT = 100
CORS_ORIGINS = ["*"]  # Allow all origins
```

### Model (run_model.py)
```python
MIN_WORD_COUNT = 100
CHUNK_SIZE = 120
MODEL_NAME = "t5-base"
```

### Frontend (script.js)
```javascript
const API_URL = 'http://localhost:8000/api/summarize'
const FILE_API_URL = 'http://localhost:8000/api/summarize_file'
const MAX_FILE_SIZE_MB = 10
```

## Deployment Considerations

### Development
- Frontend: `python -m http.server 3000`
- Backend: `uvicorn app:app --reload --port 8000`
- CORS: Enabled for all origins

### Production
- Frontend: Nginx/Apache static hosting
- Backend: Gunicorn + Uvicorn workers
- CORS: Restrict to specific domains
- HTTPS: Required for production
- Model: Consider GPU acceleration

## Performance Metrics

- **Model Load Time**: ~5-10 seconds (first run)
- **Inference Speed**: 1-3 seconds per chunk (CPU)
- **Memory Usage**: ~2-3 GB (model loaded)
- **Max Concurrent**: Limited by available RAM
- **File Processing**: ~1 second per MB

---

**Last Updated**: February 4, 2026
