# 🎓 VIVA PREPARATION GUIDE
**Text Summarization System using T5 Transformer**

---

## 📋 **Quick Project Overview**

**Project Name:** AI-Powered Text Summarization System  
**Model:** T5-base (Google's Text-to-Text Transfer Transformer)  
**Backend:** FastAPI (Python)  
**Frontend:** HTML/CSS/JavaScript  
**Key Feature:** Converts long documents into bullet-point summaries

---

## 🎯 **What Does Your Project Do?**

**Simple Answer:**
"Our system takes long documents (text files, PDFs, Word documents) and automatically generates short, bullet-point summaries using AI. Users can upload files or paste text through a web interface, and get instant summaries."

**Example:**
```
Input (200 words): "Artificial Intelligence has revolutionized..."
Output: 
Title: Artificial Intelligence Healthcare Finance

• AI simulates human cognitive functions
• Machine learning improves from data
• Used in healthcare for diagnosis
• Financial sector uses for fraud detection
```

---

## 🏗️ **System Architecture**

```
┌─────────────────────────────────────────────┐
│         USER (Web Browser)                  │
└──────────────────┬──────────────────────────┘
                   │ HTTP Request
                   ▼
┌─────────────────────────────────────────────┐
│    FRONTEND (Port 3000)                     │
│    • index.html - UI structure              │
│    • script.js  - Logic                     │
│    • style.css  - Styling                   │
└──────────────────┬──────────────────────────┘
                   │ POST /api/summarize
                   ▼
┌─────────────────────────────────────────────┐
│    BACKEND API (Port 8000)                  │
│    • FastAPI Server (app.py)                │
│    • File readers (DOCX, PDF, TXT)          │
│    • Validation (100+ words)                │
└──────────────────┬──────────────────────────┘
                   │ Function call
                   ▼
┌─────────────────────────────────────────────┐
│    AI MODEL (run_model.py)                  │
│    • T5-base transformer                    │
│    • Text chunking (120 words)              │
│    • Summarization pipeline                 │
│    • Bullet-point formatting                │
└─────────────────────────────────────────────┘
```

---

## 🤖 **Model Details**

### **What is T5?**
- **Full Name:** Text-to-Text Transfer Transformer
- **Created by:** Google Research
- **Size:** ~220M parameters (T5-base)
- **Training:** Pretrained on C4 dataset (750GB of text)
- **Architecture:** Encoder-Decoder Transformer

### **Why T5?**
1. ✅ State-of-the-art for summarization
2. ✅ Pretrained (no need to train from scratch)
3. ✅ Industry standard (used by Google, Microsoft)
4. ✅ Supports multiple tasks (summarization, translation, Q&A)

### **Pretrained vs Fine-tuned**
| Aspect | Pretrained (We Use) | Fine-tuned (Optional) |
|--------|-------------------|---------------------|
| Model | T5-base | T5-small + our data |
| Training | ❌ Not needed | ✅ 30-60 minutes |
| Quality | ✅ Excellent | ✅ Specialized |
| Ready to use | ✅ Immediate | ⏱️ After training |

---

## 📁 **Project Structure**

```
KIEK_CSM_TEAM-6/
│
├── 📄 README.md              ⭐ Main documentation
├── 📄 ARCHITECTURE.md        ⭐ System design
├── 📄 DEPLOYMENT_READY.md    ⭐ Deployment guide
├── 📄 QUICK_START.md         ⭐ Quick commands
├── 📄 requirements.txt       ⭐ Dependencies
├── 📄 run_model.py           ⭐ Model interface
│
├── 📁 .venv/                 # Virtual environment
│
└── 📁 project/
    ├── 📁 backend/           # API Server
    │   ├── app.py           # Main server (150 lines)
    │   ├── requirements.txt
    │   ├── models/          # T5 model files (242 MB)
    │   └── utils/           # File readers
    │       ├── read_docx.py
    │       ├── read_pdf.py
    │       └── summarize.py
    │
    ├── 📁 frontend/         # Web UI
    │   ├── index.html      # UI structure
    │   ├── script.js       # Frontend logic
    │   └── style.css       # Styling
    │
    └── 📁 training/        # Training scripts (optional)
        ├── fine_tune.py    # Train custom model
        ├── evaluate.py     # Test model quality
        └── dataset/        # Training data
            ├── train.json  # 25 examples
            └── test.json   # 2 examples
```

---

## 🔧 **How to Run the Project**

### **Terminal 1: Backend**
```powershell
cd project/backend
uvicorn app:app --reload --port 8000
```

### **Terminal 2: Frontend**
```powershell
cd project/frontend
python -m http.server 3000
```

### **Browser**
```
http://localhost:3000
```

---

## 💬 **Common Viva Questions & Answers**

### **Q1: Why did you choose T5 model?**
**Answer:**
"We chose T5-base because:
1. It's a state-of-the-art transformer model from Google
2. Pretrained on 750GB of text data
3. Excellent for text-to-text tasks like summarization
4. Industry standard - used by major companies
5. No need to train from scratch, saving time and resources"

---

### **Q2: Did you train the model yourself?**
**Answer:**
"We use a pretrained T5-base model, which is the industry best practice. The model was already trained by Google on massive datasets. However, we have a complete fine-tuning pipeline ready in the `training/` folder with:
- `fine_tune.py` script for custom training
- 25 training examples in `train.json`
- Evaluation script to test quality

We can fine-tune anytime for domain-specific improvements, but the pretrained model works excellently for our use case."

---

### **Q3: What is the minimum input size?**
**Answer:**
"The system requires a minimum of 100 words. This ensures:
1. Enough content for meaningful summarization
2. Better quality output
3. Avoids trivial summaries

If a file has less than 100 words, we show a user-friendly error message suggesting to use the 'Paste Text' section instead."

---

### **Q4: What file formats do you support?**
**Answer:**
"We support three formats:
1. **TXT** - Plain text files
2. **DOCX** - Microsoft Word documents (using python-docx library)
3. **PDF** - PDF files (using pypdf library)

Maximum file size is 10 MB. We extract text from these files using specialized readers in the `utils/` folder."

---

### **Q5: How does the summarization work?**
**Answer:**
"The process has 6 steps:
1. **Validation** - Check minimum 100 words
2. **Chunking** - Split into 120-word chunks
3. **T5 Processing** - Each chunk processed by model
4. **Deduplication** - Remove redundant points
5. **Title Generation** - Extract key concepts
6. **Formatting** - Output as bullet points

The T5 model uses encoder-decoder architecture to understand context and generate abstractive summaries."

---

### **Q6: What is the difference between abstractive and extractive summarization?**
**Answer:**
"**Extractive:** Copies important sentences directly from text
**Abstractive:** Generates NEW sentences (what we use)

Example:
- Input: 'The company reported strong quarterly earnings'
- Extractive: 'The company reported strong quarterly earnings'
- Abstractive: 'Company shows excellent financial performance'

Our T5 model does abstractive summarization, which is more intelligent and human-like."

---

### **Q7: How do frontend and backend communicate?**
**Answer:**
"They communicate via REST API:
1. Frontend sends HTTP POST to `http://localhost:8000/api/summarize`
2. Backend receives JSON: `{\"text\": \"...\"}`
3. Backend processes with AI model
4. Backend returns JSON: `{\"summary\": \"...\"}`
5. Frontend displays the result

We use CORS middleware to allow cross-origin requests during development."

---

### **Q8: What technologies did you use?**
**Answer:**
**Backend:**
- FastAPI (web framework)
- Uvicorn (ASGI server)
- Transformers (Hugging Face)
- PyTorch (deep learning)
- python-docx, pypdf (file readers)

**Frontend:**
- HTML5 (structure)
- Vanilla JavaScript (logic)
- CSS3 (styling)

**AI/ML:**
- T5-base (Google)
- SentencePiece (tokenization)"

---

### **Q9: What is a virtual environment (.venv)?**
**Answer:**
"A virtual environment is an isolated Python installation for this project only. It:
1. Contains all project-specific packages
2. Doesn't affect other projects
3. Makes the project portable
4. Prevents version conflicts

We activate it with `.\.venv\Scripts\activate` and it contains all dependencies from `requirements.txt`."

---

### **Q10: Can you explain the training dataset?**
**Answer:**
"We have a curated dataset with 25 diverse examples across 5 categories:
- **Technology** (8): SQL, Cloud, IoT, Blockchain, etc.
- **Healthcare** (4): Vaccinations, AI in Healthcare, etc.
- **Environment** (4): Climate Change, Renewable Energy, etc.
- **Business** (4): Remote Work, FinTech, etc.
- **Science** (5): Machine Learning, Space, etc.

Each example has input text and expected bullet-point summary. This is used IF we want to fine-tune the model for our specific format."

---

## 🎯 **Key Features to Highlight**

1. ✅ **Smart Validation** - 100-word minimum with helpful errors
2. ✅ **Multiple Formats** - TXT, DOCX, PDF support
3. ✅ **Abstractive AI** - Generates new sentences, not just extraction
4. ✅ **Bullet Points** - Structured, easy-to-read output
5. ✅ **Modern UI** - Clean, responsive web interface
6. ✅ **Production Ready** - Error handling, validation, CORS
7. ✅ **Scalable** - Can fine-tune for specific domains

---

## 📊 **Technical Specifications**

| Component | Details |
|-----------|---------|
| **Model** | T5-base (220M parameters) |
| **Input** | 100+ words (max 10 MB files) |
| **Output** | Bullet-point summary with title |
| **Formats** | TXT, DOCX, PDF |
| **Backend** | FastAPI + Python 3.12 |
| **Frontend** | HTML/CSS/JS |
| **Ports** | 8000 (backend), 3000 (frontend) |
| **Response Time** | 1-3 seconds per chunk |

---

## 🚀 **Demo Flow for Viva**

### **Step 1: Show Running Servers**
```powershell
# Show backend running
# Terminal shows: "Uvicorn running on http://127.0.0.1:8000"

# Show frontend running  
# Terminal shows: "Serving HTTP on port 3000"
```

### **Step 2: Open Browser**
```
Navigate to http://localhost:3000
```

### **Step 3: Demo Text Input**
```
1. Click "Paste Text" tab
2. Paste sample text (150+ words)
3. Click "Summarize"
4. Show bullet-point output
```

### **Step 4: Demo File Upload**
```
1. Click "Upload File" tab
2. Upload sample_text.txt
3. Click "Summarize"
4. Show results
```

### **Step 5: Show Error Handling**
```
1. Upload small file (<100 words)
2. Show error: "File is too small (X words). Please use Paste Text section."
```

### **Step 6: Show Code**
```powershell
# Show main server file
notepad project\backend\app.py

# Show model interface
notepad run_model.py

# Show frontend
notepad project\frontend\index.html
```

---

## 📚 **Important Files to Know**

| File | Lines | Purpose |
|------|-------|---------|
| `run_model.py` | 203 | Model interface & summarization logic |
| `backend/app.py` | 150 | FastAPI server & endpoints |
| `frontend/script.js` | 370 | Frontend logic & API calls |
| `training/fine_tune.py` | 91 | Model training script |
| `training/evaluate.py` | 61 | Model evaluation script |

---

## ✅ **Final Checklist Before Viva**

- [ ] Both servers running (backend + frontend)
- [ ] Browser open at localhost:3000
- [ ] Sample files ready for demo
- [ ] Know model name (T5-base)
- [ ] Know minimum words (100)
- [ ] Know supported formats (TXT, DOCX, PDF)
- [ ] Understand pretrained vs fine-tuned
- [ ] Can explain architecture diagram
- [ ] Can show training scripts
- [ ] Can demonstrate error handling

---

**Good Luck! 🎓**

**Remember:** You're using industry best practices (pretrained models, REST API, modern web stack). Be confident!

---

**Last Updated:** February 4, 2026  
**Status:** ✅ Viva Ready
