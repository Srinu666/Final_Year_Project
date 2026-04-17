# Complete Tech Stack Guide (Readable Version)

This document explains all technical components used in your project in simple, clean sentences.

---

## 1) Programming Languages Used

### Python
Python is the main language of this project. It is used in the summarization engine (`run_model.py`), backend API (`project/backend/app.py`), utility modules, training scripts, and test scripts. Python is needed because it has the strongest ecosystem for NLP and machine learning. It contributes by handling text processing, model inference, API services, and file extraction.

### JavaScript
JavaScript is used in `project/frontend/script.js`. It is needed to make the frontend interactive, call backend APIs, and update output dynamically in the browser. It contributes by connecting user actions to backend summarization services.

### HTML
HTML is used in `project/frontend/index.html` to define the page structure. It is needed to create file upload controls, text input areas, buttons, and output sections. It contributes by providing the user-facing interface layout.

### CSS
CSS is used in `project/frontend/style.css` to style the application. It is needed for responsive design, visual consistency, and usability. It contributes by delivering a clean dark UI with colorful buttons and better readability.

### Markdown
Markdown is used in `README.md` and files inside `docs/`. It is needed for documentation and project communication. It contributes by making setup, architecture, and technical notes easy to share and maintain.

### JSON and CSV
JSON and CSV are used in dataset files inside `project/frontend/training/dataset/`. They are needed for machine learning training and evaluation data storage. They contribute by supporting repeatable fine-tuning and model testing workflows.

---

## 2) AI Models Used

### Main Generation Model: `google/flan-t5-base`
The project uses `google/flan-t5-base` as the core text generation model. It is configured in `run_model.py` through the Transformers `text2text-generation` pipeline. It is needed because it follows instructions better and generates cleaner summaries/titles than basic prompt styles. It contributes by generating both summarized content and final titles.

### Semantic Similarity Model: `all-MiniLM-L6-v2`
The project uses `all-MiniLM-L6-v2` through `sentence-transformers`. It is needed for semantic deduplication and similarity checks. It contributes by removing repeated bullet points and validating whether generated titles are too close to the source opening text.

### Keyword Fallback Layer: KeyBERT
KeyBERT is used as a fallback strategy for title generation. It is needed when direct model title output fails validation. It contributes by extracting meaningful keywords and helping build a cleaner fallback title without using weak subject-style prompts.

---

## 3) Backend Framework and API Tools

### FastAPI
FastAPI is used in `project/backend/app.py`. It is needed to expose APIs quickly with strong validation and high performance. It contributes by providing endpoints such as `/api/summarize`, `/api/summarize_file`, and `/api/health`.

### Uvicorn
Uvicorn is the ASGI server used to run FastAPI. It is needed to host the backend app in local and deployment-style environments. It contributes by serving API requests reliably.

### Pydantic
Pydantic is used for request schemas (for example `TextIn`). It is needed for input validation and clean data parsing. It contributes by preventing malformed payloads from entering core logic.

### CORS Middleware
CORS middleware is enabled in backend setup. It is needed so frontend requests can reach backend APIs during development. It contributes by allowing smooth browser-to-API integration.

### python-multipart
This package is required for file upload handling in FastAPI. It contributes by enabling PDF/DOCX/TXT upload summarization endpoints.

---

## 4) NLP and Supporting Libraries

### transformers
Transformers provides model loading, tokenizer loading, and generation pipeline functionality. It is needed for modern NLP model execution. It contributes by powering Flan-T5 inference.

### torch
PyTorch is the computation backend for model inference. It is needed because Transformers models depend on it. It contributes by executing neural model operations.

### sentence-transformers
This library provides embedding models and similarity utilities. It is needed for semantic quality checks. It contributes by improving bullet uniqueness and title quality control.

### nltk
NLTK is used for sentence tokenization (`punkt`). It is needed for cleaner sentence splitting. It contributes by improving bullet extraction and fallback text segmentation.

### keybert
KeyBERT is used for keyword extraction during title fallback. It is needed for robust alternative title generation. It contributes by improving title relevance and readability when initial title output is weak.

### sentencepiece
SentencePiece is required by T5-family tokenization. It contributes by ensuring model inputs are tokenized correctly.

### protobuf
Protobuf is included for dependency compatibility across model libraries. It contributes by reducing environment conflicts.

### python-docx and pypdf
`python-docx` reads DOCX files and `pypdf` reads PDF files. They are needed for multi-format input support. They contribute by enabling document summarization beyond plain text.

---

## 5) Frontend Technology Stack

The frontend uses `index.html`, `style.css`, and `script.js`.

`index.html` defines UI structure such as upload mode, paste mode, action buttons, and output blocks.

`style.css` defines visual design, spacing, theme, and button styles.

`script.js` handles user events, file validation, API calls, error handling, and output rendering.

Font Awesome is used from CDN to show action icons clearly.

This frontend stack is needed to provide user-friendly interaction with the summarization backend. It contributes by turning model/API logic into an easy workflow for end users.

---

## 6) Testing and Validation Components

`tests/test_api.py` is used to quickly test API endpoint responses.

`tests/test_load.py` is used to verify whether local model files can be loaded correctly.

`python -m py_compile` is used for quick syntax validation of Python files.

These tools are needed to catch integration and loading issues early. They contribute by making the project more reliable before demo or deployment.

---

## 7) Project and Environment Tools

Git is used for version control.

VS Code is used as the development environment.

`.venv` is used to isolate Python dependencies.

`python -m http.server` is used to serve frontend static files locally.

These tools are needed for stable development workflow. They contribute by improving collaboration, reproducibility, and local testing speed.

---

## 8) API Endpoints in Use

`POST /api/summarize` is used to summarize raw text.

`POST /api/summarize_file` is used to summarize uploaded TXT, PDF, or DOCX files.

`GET /api/health` is used to check backend availability.

These endpoints are needed to expose model functionality to UI and external clients. They contribute by separating frontend interaction from backend processing cleanly.

---

## 9) Runtime Flow (End-to-End)

The user submits text or a file from the frontend.

The backend validates input and extracts text if the input is a document.

`run_model.py` applies chunking with `CHUNK_WORDS = 220`, generates summary text with Flan-T5, and builds bullet points.

The semantic model removes near-duplicate bullets and checks title similarity.

If title generation quality is low, KeyBERT-based keyword fallback is used.

The final output is returned as a structured response containing a title and bullet summary.

---

## 10) Current Key Runtime Configuration

The system currently enforces these important values in `run_model.py`:

- Minimum input words: `100`
- Chunk size: `220` words
- Minimum bullet points: `5`
- Title length target: `5 to 9 words`
- Primary model: `google/flan-t5-base`
- Semantic model: `all-MiniLM-L6-v2`

These settings are needed to maintain output quality and consistency. They contribute by reducing incomplete summaries, repeated bullets, and copied-style titles.

---

## 11) Final Technical Summary

This project is a complete NLP application built with Python, FastAPI, and a web frontend. It uses Flan-T5 for generation, sentence-transformers for semantic quality control, and KeyBERT for smart title fallback. The architecture supports text and file inputs, enforces quality constraints, and produces structured summary output suitable for real usage and demos.
