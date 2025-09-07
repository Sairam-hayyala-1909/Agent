# RAG (Retrieval-Augmented Generation) Application

A production-ready Flask RAG service using FAISS for retrieval, Sentence Transformers for embeddings, and small LLMs for answer generation. Includes an enhanced variant with retrieval metrics (Precision@K, Recall@K, MRR).

## Features

- **PDF Reading**: text extraction via `PyPDF2`
- **Chunking**: `RecursiveCharacterTextSplitter` (1000 chars, 200 overlap)
- **Vector DB**: FAISS (cosine similarity via L2-normalized inner product)
- **Embeddings**: `all-MiniLM-L6-v2`
- **LLMs**:
  - CPU: `microsoft/DialoGPT-medium` (default)
  - GPU: `mistralai/Mistral-7B-Instruct-v0.1` (optional, gated model)
- **Flask API**: initialize, upload, query, status
- **Metrics (optional app)**: Precision@K, Recall@K, MRR, timing, similarity stats, history
- **Tooling**: Makefile (Windows), Batch/PowerShell setup, Postman collection, demo and tests

## Repo layout

```
RAG_POC/
├── app.py                     # Full app (Mistral 7B, GPU & token required)
├── app_simple.py              # Simple app (DialoGPT, CPU)
├── app_enhanced.py            # Recommended CPU app (better prompting/fallbacks)
├── app_with_metrics.py        # Enhanced app + retrieval metrics
├── requirements.txt           # GPU/full deps
├── requirements_simple.txt    # CPU deps
├── setup.py                   # Auto setup
├── setup.bat | setup.ps1      # Windows setup scripts
├── Makefile                   # Windows-friendly make targets
├── sample.pdf                 # Sample document
├── postman_collection.json    # Postman requests
├── output_file.py             # Simple client (API + question)
├── output_file_with_metrics.py# Client with metrics output
├── run_demo.py                # End-to-end demo
├── test_client.py             # Basic API test
├── test_questions.py          # Multi-question test
├── test_imports.py            # Sanity import checks
├── test_metrics.py            # Metrics API tests
└── METRICS_README.md          # Metrics docs
```

## Quick start

Pick one of the following:

### Option A) One-command setup
```bash
# Makefile (if `make` is available on Windows)
make all

# or Batch (Windows CMD)
setup.bat all

# or PowerShell
./setup.ps1 all
```
This creates a venv, installs deps, creates `sample.pdf`, and starts the API.

### Option B) Manual
```bash
python -m venv rag_env
rag_env\Scripts\activate
pip install --upgrade pip
pip install -r requirements_simple.txt
python create_sample_pdf.py
python app_enhanced.py
```
API runs at `http://localhost:5000`.

## Makefile usage (Windows)
```bash
make setup            # venv + deps + sample.pdf
make start-app        # run app_enhanced.py
make start-metrics    # run app_with_metrics.py
make test-app         # run output_file.py
make test-metrics     # run output_file_with_metrics.py
make test-metrics-detailed  # run test_metrics.py
make test-questions   # multi-question test
make demo             # run_demo.py
make status           # env/files status
make clean            # remove temps
make clean-all        # remove venv + temps
```
If `make` is unavailable, use `setup.bat` or `setup.ps1` with the same command names.

## Run variants

- Recommended (CPU):
```bash
python app_enhanced.py
```
- With retrieval metrics:
```bash
python app_with_metrics.py
```
- GPU + Mistral (gated, needs token & VRAM ≥16GB):
```bash
python app.py
```

## API

Base URL: `http://localhost:5000`

- Health
```bash
GET /health
```
- Initialize models
```bash
POST /initialize
```
- Upload PDF
```bash
POST /upload_pdf   (form-data: file=<your.pdf>)
```
- Query (enhanced/metrics app accepts `k`)
```bash
POST /query
# body
{ "question": "Your question", "k": 10 }
```
- Status
```bash
GET /status
```

### Metrics endpoints (app_with_metrics.py)
- Last query metrics
```bash
GET /metrics
```
- Aggregate metrics across queries
```bash
GET /metrics/aggregate
```
- Metrics history
```bash
GET /metrics/history
```

## Python client examples

Basic (returns answer):
```bash
python output_file.py http://localhost:5000 "What are the key areas of AI?"
```
With metrics:
```bash
python output_file_with_metrics.py http://localhost:5000 "What is the future of AI?" 10
```
Multi-question test:
```bash
python test_questions.py
```
End-to-end demo:
```bash
python run_demo.py
```

## Retrieval metrics (when using metrics app)

- **Precision@K**: fraction of top-K retrieved docs that are relevant
- **Recall@K**: fraction of all relevant docs found within top-K
- **MRR**: reciprocal rank of first relevant doc
- Additional: retrieval time, similarity stats, retrieved indices/scores, history, aggregates

See `METRICS_README.md` for formulas, examples, and tips.

## Notes & troubleshooting

- First-time model downloads can take a few minutes
- For Mistral 7B you must request access and use a HF token
- PowerShell execution policy (if needed):
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
- If you see OOM issues, use `app_enhanced.py` (CPU) and smaller batch sizes
- Recreate environment if broken:
```bash
rmdir /s /q rag_env  # on Windows CMD
python -m venv rag_env
rag_env\Scripts\activate
pip install -r requirements_simple.txt
```
