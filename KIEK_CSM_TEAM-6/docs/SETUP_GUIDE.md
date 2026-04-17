# Complete Setup and Connection Guide

## 🎯 Overview

This guide explains how the **Model**, **Backend**, and **Frontend** are connected and how to set everything up properly.

---

## 🔗 System Connections

### Connection Flow
```
Frontend (Port 3000)
    ↓ HTTP POST
Backend API (Port 8000)
    ↓ Python Import
Summarization Engine (run_model.py)
    ↓ Transformers Library
T5 Model (Hugging Face)
```

---

## 📦 Installation Steps

### Step 1: Install Python Dependencies

```powershell
# Navigate to project root
cd c:\Users\srinu\OneDrive\Desktop\KIEK_CSM_TEAM-6

# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\activate

# Install all dependencies
pip install -r requirements.txt
```

**What this installs:**
- FastAPI & Uvicorn (Backend server)
- Transformers & PyTorch (AI model)
- python-docx & pypdf (File processing)

---

## 🔌 Component Connections

### 1. Model → Backend Connection

**File**: `project/backend/app.py`

```python
# Line 24-31: Backend imports the model
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[2]))

from run_model import make_summarizer
summarize_func, _ = make_summarizer()
```

**How it works:**
1. Backend adds project root to Python path
2. Imports `make_summarizer()` from `run_model.py`
3. Initializes the T5 model once on startup
4. Reuses the same model instance for all requests

---

### 2. Backend → Frontend Connection

**Frontend File**: `project/frontend/script.js`

```javascript
// Lines 5-6: API endpoints
const API_URL = 'http://localhost:8000/api/summarize';
const FILE_API_URL = 'http://localhost:8000/api/summarize_file';
```

**Backend File**: `project/backend/app.py`

```python
# Lines 15-21: CORS configuration
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows frontend on port 3000
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**How it works:**
1. Frontend sends HTTP POST requests to backend
2. CORS middleware allows cross-origin requests
3. Backend processes request and returns JSON
4. Frontend displays the result

---

### 3. Model Loading Process

**File**: `run_model.py`

```python
# Lines 73-79: Model initialization
def make_summarizer():
    print("Loading T5-base model...")
    from transformers import pipeline
    summarizer_pipeline = pipeline("summarization", model="t5-base")
    
    def summarize_text(text: str) -> str:
        # Summarization logic
        ...
    
    return summarize_text, True
```

**First Run:**
1. Downloads T5-base model (~220MB) from Hugging Face
2. Saves to `~/.cache/huggingface/`
3. Takes 10-30 seconds depending on internet speed

**Subsequent Runs:**
1. Loads model from cache
2. Takes 5-10 seconds

---

## 🚀 Running the Complete System

### Terminal 1: Start Backend

```powershell
# Activate virtual environment
.\.venv\Scripts\activate

# Navigate to backend
cd project/backend

# Start server
uvicorn app:app --reload --port 8000
```

**Expected Output:**
```
Loading T5-base model...
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

---

### Terminal 2: Start Frontend

```powershell
# Navigate to frontend
cd project/frontend

# Start HTTP server
python -m http.server 3000
```

**Expected Output:**
```
Serving HTTP on :: port 3000 (http://[::]:3000/) ...
```

---

### Browser: Access Application

1. Open browser
2. Go to: `http://localhost:3000`
3. You should see the summarization interface

---

## 🧪 Testing the Connections

### Test 1: Backend Health Check

```powershell
# In a new terminal
curl http://localhost:8000/api/health
```

**Expected Response:**
```json
{"status":"ok"}
```

---

### Test 2: Text Summarization

```powershell
# Test with sample text
curl -X POST http://localhost:8000/api/summarize `
  -H "Content-Type: application/json" `
  -d '{\"text\":\"Artificial Intelligence has revolutionized many industries. Machine learning algorithms can now process vast amounts of data. Deep learning models achieve human-level performance in many tasks. Natural language processing enables computers to understand human language. Computer vision allows machines to interpret visual information. AI is transforming healthcare, finance, and transportation. However, ethical concerns about AI bias and privacy remain important. Researchers continue to develop more advanced AI systems. The future of AI holds both promise and challenges. Responsible AI development is crucial for society. AI systems must be transparent and accountable. Collaboration between humans and AI will shape the future. Education about AI is becoming increasingly important. Governments are developing AI regulations and policies. The AI revolution is just beginning.\"}'
```

**Expected Response:**
```json
{
  "summary": "Title: Artificial Intelligence Machine Learning...\n\n-- AI revolutionizes industries through advanced algorithms\n-- Machine learning processes vast data amounts\n..."
}
```

---

### Test 3: File Upload

1. Open `http://localhost:3000` in browser
2. Click "Upload File" mode
3. Upload `sample_text.txt`
4. Click "Summarize"
5. Should see summary output

---

## 🔧 Troubleshooting Connections

### Problem: "Connection Refused" Error

**Cause:** Backend not running

**Solution:**
```powershell
cd project/backend
uvicorn app:app --reload --port 8000
```

---

### Problem: "CORS Error" in Browser Console

**Cause:** CORS not configured properly

**Solution:** Check `app.py` lines 15-21:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Must allow all origins for local dev
    ...
)
```

---

### Problem: "Module not found: run_model"

**Cause:** Python path not set correctly

**Solution:** Check `app.py` lines 24-26:
```python
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[2]))
```

This adds the project root to Python path.

---

### Problem: Model Download Fails

**Cause:** Network issues or Hugging Face down

**Solution:**
```powershell
# Pre-download model manually
python -c "from transformers import pipeline; pipeline('summarization', model='t5-base')"
```

---

### Problem: "File too small" Error

**Cause:** File has less than 100 words

**Solution:** This is expected behavior. Use files with 100+ words or use the "Paste Text" section for shorter content.

---

## 📊 Data Flow Example

### Complete Request Flow

1. **User Action:**
   - User uploads `document.docx` via frontend

2. **Frontend Processing:**
   ```javascript
   // script.js line 87-88
   const form = new FormData();
   form.append('file', selectedFile, selectedFile.name);
   ```

3. **HTTP Request:**
   ```
   POST http://localhost:8000/api/summarize_file
   Content-Type: multipart/form-data
   Body: [file data]
   ```

4. **Backend Processing:**
   ```python
   # app.py line 84-90
   if ext == 'docx':
       text = read_docx(tmp_path)
   
   # Line 95-101
   word_count = len(text.split())
   if word_count < 100:
       raise HTTPException(...)
   ```

5. **Model Processing:**
   ```python
   # run_model.py line 84-151
   def summarize_text(text: str) -> str:
       _validate_input(text)
       chunks = _split_into_chunks(text)
       # Process with T5...
       return formatted_summary
   ```

6. **Response:**
   ```json
   {
     "summary": "Title: ...\n\n-- Point 1\n-- Point 2\n..."
   }
   ```

7. **Frontend Display:**
   ```javascript
   // script.js line 100-108
   outputBox.textContent = summary;
   document.getElementById('outputCard').style.display = 'block';
   ```

---

## 🎓 Understanding the Architecture

### Why This Structure?

1. **Separation of Concerns:**
   - Frontend: User interface only
   - Backend: API and business logic
   - Model: AI processing only

2. **Modularity:**
   - Each component can be updated independently
   - Easy to test individual parts
   - Can swap models without changing frontend

3. **Scalability:**
   - Backend can handle multiple frontends
   - Model can be moved to separate service
   - Easy to add caching, load balancing, etc.

---

## 📝 Configuration Files

### Backend Configuration
**File:** `project/backend/app.py`
- Lines 11-21: FastAPI setup & CORS
- Lines 24-36: Model initialization
- Lines 52: Max file size (10 MB)
- Lines 95-100: Word count validation (100 words)

### Frontend Configuration
**File:** `project/frontend/script.js`
- Lines 5-6: API URLs
- Line 7: Max file size (10 MB)
- Lines 50-56: Allowed file types (txt, docx, pdf)

### Model Configuration
**File:** `run_model.py`
- Line 13: Minimum word count (100)
- Line 14: Chunk size (120 words)
- Lines 17-25: Stop words for title generation

---

## ✅ Verification Checklist

After setup, verify:

- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip list` shows transformers, fastapi, etc.)
- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] Health check returns `{"status":"ok"}`
- [ ] Can access `http://localhost:3000` in browser
- [ ] Can upload file and get summary
- [ ] Can paste text and get summary
- [ ] Error messages display properly

---

## 🎯 Quick Reference

### Start Everything
```powershell
# Terminal 1
.\.venv\Scripts\activate
cd project/backend
uvicorn app:app --reload --port 8000

# Terminal 2
cd project/frontend
python -m http.server 3000

# Browser
http://localhost:3000
```

### Stop Everything
```
Ctrl+C in both terminals
```

### Reset Everything
```powershell
# Stop servers (Ctrl+C)
# Deactivate venv
deactivate

# Remove venv
Remove-Item -Recurse -Force .venv

# Reinstall
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

---

**Last Updated**: February 4, 2026  
**Status**: ✅ Complete Setup Guide
