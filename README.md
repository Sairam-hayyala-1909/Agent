# RAG (Retrieval-Augmented Generation) Application

A Flask-based RAG application that uses FAISS vector database, Sentence Transformers, and language models for document question-answering.

## Features

- **PDF Reading**: Extract text from PDF documents
- **Text Splitting**: RecursiveCharacterTextSplitter for optimal chunking
- **Vector Database**: FAISS for efficient similarity search
- **Embeddings**: Sentence Transformers (all-MiniLM-L6-v2)
- **Language Models**: Mistral 7B (GPU) or DialoGPT (CPU)
- **Flask API**: RESTful endpoints for easy integration
- **Postman/Requests Support**: Ready for testing with API clients

## Quick Start

1. **Run the setup script:**
```bash
python setup.py
```

2. **Start the application:**
```bash
# For systems with GPU (16GB+ VRAM recommended)
python app.py

# For CPU-only systems
python app_simple.py
```

3. **Test the application:**
```bash
python run_demo.py
```

## Installation

### Option 1: Automatic Setup
```bash
python setup.py
```

### Option 2: Manual Setup

1. Install Python dependencies:
```bash
# For GPU systems
pip install -r requirements.txt

# For CPU-only systems
pip install -r requirements_simple.txt
```

2. Make sure you have sufficient memory:
   - GPU: 16GB+ VRAM for Mistral 7B
   - CPU: 8GB+ RAM for DialoGPT

## Usage

### 1. Start the Flask Application

```bash
# For GPU systems (Mistral 7B)
python app.py

# For CPU-only systems (DialoGPT)
python app_simple.py
```

The API will be available at `http://localhost:5000`

### 2. API Endpoints

#### Health Check
```bash
GET /health
```

#### Initialize Models
```bash
POST /initialize
```

#### Upload PDF
```bash
POST /upload_pdf
Content-Type: multipart/form-data
Body: file (PDF file)
```

#### Query Documents
```bash
POST /query
Content-Type: application/json
Body: {"question": "Your question here"}
```

#### Get Status
```bash
GET /status
```

### 3. Testing with Python Requests

```python
import requests

# Initialize models
response = requests.post("http://localhost:5000/initialize")
print(response.json())

# Upload PDF
with open("your_document.pdf", "rb") as file:
    files = {"file": file}
    response = requests.post("http://localhost:5000/upload_pdf", files=files)
    print(response.json())

# Query documents
data = {"question": "What is the main topic of this document?"}
response = requests.post("http://localhost:5000/query", json=data)
print(response.json())
```

### 4. Testing with Postman

Import the provided Postman collection: `postman_collection.json`

1. **Initialize Models**:
   - Method: POST
   - URL: `http://localhost:5000/initialize`
   - Body: None

2. **Upload PDF**:
   - Method: POST
   - URL: `http://localhost:5000/upload_pdf`
   - Body: form-data
   - Key: file, Type: File, Value: [Select your PDF file]

3. **Query Documents**:
   - Method: POST
   - URL: `http://localhost:5000/query`
   - Headers: Content-Type: application/json
   - Body: `{"question": "Your question here"}`

## Configuration

### Model Settings

- **Embedding Model**: all-MiniLM-L6-v2 (384 dimensions)
- **Language Models**: 
  - GPU: mistralai/Mistral-7B-Instruct-v0.1
  - CPU: microsoft/DialoGPT-medium
- **Text Chunk Size**: 1000 characters
- **Chunk Overlap**: 200 characters
- **Retrieval Count**: 3 most relevant chunks

### Performance Notes

- First model loading may take several minutes
- GPU memory usage: ~14-16GB for Mistral 7B
- CPU memory usage: ~2-4GB for DialoGPT
- CPU fallback available but slower
- Consider using quantized models for lower memory usage

## Example Usage

```python
# Using the test client
python test_client.py

# Using the demo script
python run_demo.py
```

## Error Handling

The application includes comprehensive error handling for:
- Model loading failures
- PDF processing errors
- Vector database issues
- Query processing problems

## Dependencies

- Flask 2.3.3
- FAISS-CPU 1.7.4
- Sentence Transformers 2.2.2
- Transformers 4.35.2
- PyTorch 2.1.0
- PyPDF2 3.0.1
- LangChain 0.0.350

## File Structure

```
RAG_POC/
├── app.py                    # Main application (Mistral 7B)
├── app_simple.py            # Simple application (DialoGPT)
├── requirements.txt         # Dependencies for GPU version
├── requirements_simple.txt  # Dependencies for CPU version
├── setup.py                 # Setup script
├── test_client.py           # Test client
├── run_demo.py              # Demo script
├── postman_collection.json  # Postman collection
├── sample.pdf               # Sample PDF for testing
└── README.md                # This file
```

## Troubleshooting

1. **Out of Memory**: Reduce batch size or use CPU-only mode
2. **Model Loading Issues**: Check internet connection and disk space
3. **PDF Processing Errors**: Ensure PDF is not password-protected
4. **Slow Performance**: Consider using smaller models or GPU acceleration

## License

This project is for educational and research purposes.
