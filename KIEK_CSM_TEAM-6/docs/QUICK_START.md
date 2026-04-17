# Quick Start Guide

Get the Document Summarizer running in **3 minutes**.

## 🚀 Quick Setup

### 1. Install Dependencies
```powershell
cd c:\Users\srinu\OneDrive\Desktop\KIEK_CSM_TEAM-6
pip install -r requirements.txt
```

### 2. Start Backend
```powershell
# Run from the PROJECT ROOT (not from project\backend)
cd c:\Users\srinu\OneDrive\Desktop\KIEK_CSM_TEAM-6
python -m uvicorn project.backend.app:app --host 127.0.0.1 --port 8000
```

### 3. Open Frontend
Simply double-click:
```
c:\Users\srinu\OneDrive\Desktop\KIEK_CSM_TEAM-6\project\frontend\index.html
```

Or use a local server:
```powershell
cd c:\Users\srinu\OneDrive\Desktop\KIEK_CSM_TEAM-6\project\frontend
python -m http.server 3000
# Then open http://localhost:3000
```

## ✅ Test It

1. **Upload a file** or **paste text** (minimum 100 words)
2. Click **"Summarize"**
3. See the output:
   - **📌 Title**: 5-9 words
   - **Key Points**: Exactly 5 bullet points

## 📌 Output Format

```
📌 Title: Five To Nine Words Example Title

Key Points:
• First key point from the beginning of the document.
• Second key point covering different aspect of the content.
• Third key point from the middle section of text.
• Fourth key point highlighting another important detail here.
• Fifth key point from the ending section summary conclusion.
```

## 🎯 Quality Rules

### Title (5-9 words)
- ✅ Original and meaningful
- ✅ No copying from input text
- ✅ No "and" or "such as"
- ✅ Doesn't start with first sentence words

### Summary (5 bullets)
- ✅ Each bullet is a complete sentence (8+ words)
- ✅ Covers beginning, middle, and ending of document
- ✅ No sentence copying from input
- ✅ No repetition between bullets
- ✅ Total length ~40% of input (always shorter)

## 🔧 Troubleshooting

### Backend not starting?
```powershell
# IMPORTANT: Always run from the PROJECT ROOT folder
cd c:\Users\srinu\OneDrive\Desktop\KIEK_CSM_TEAM-6
python -m uvicorn project.backend.app:app --host 127.0.0.1 --port 8000
```

### "Failed to fetch" error?
- Check if backend is running on http://127.0.0.1:8000
- Visit http://127.0.0.1:8000/api/health to verify

### Input too small?
- Minimum 100 words required
- Error message shows actual word count

## 📚 More Info

- Full documentation: `README.md`
- Installation guide: `docs/INSTALL_AND_TEST.md`
- Architecture details: `docs/ARCHITECTURE.md`
