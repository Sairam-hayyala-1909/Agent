import requests
import json
import time

# Base URL for the Flask API
BASE_URL = "http://localhost:5000"

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)

def test_initialize():
    """Test model initialization"""
    print("Testing model initialization...")
    response = requests.post(f"{BASE_URL}/initialize")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)
    return response.status_code == 200

def test_upload_pdf(pdf_path):
    """Test PDF upload"""
    print(f"Testing PDF upload: {pdf_path}")
    
    with open(pdf_path, 'rb') as file:
        files = {'file': file}
        response = requests.post(f"{BASE_URL}/upload_pdf", files=files)
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)
    return response.status_code == 200

def test_query(question):
    """Test query endpoint"""
    print(f"Testing query: {question}")
    
    data = {"question": question}
    response = requests.post(
        f"{BASE_URL}/query", 
        json=data,
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("-" * 50)
    return response.status_code == 200

def test_status():
    """Test status endpoint"""
    print("Testing status endpoint...")
    response = requests.get(f"{BASE_URL}/status")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("-" * 50)

def main():
    """Main test function"""
    print("RAG API Test Client")
    print("=" * 50)
    
    # Test health
    test_health()
    
    # Test initialization
    print("Initializing models (this may take a few minutes)...")
    if test_initialize():
        print("Models initialized successfully!")
    else:
        print("Failed to initialize models!")
        return
    
    # Test status
    test_status()
    
    # Test PDF upload (you need to provide a PDF file)
    pdf_path = "sample.pdf"  # Replace with your PDF file path
    print(f"Uploading PDF: {pdf_path}")
    if test_upload_pdf(pdf_path):
        print("PDF uploaded successfully!")
    else:
        print("Failed to upload PDF!")
        return
    
    # Test queries
    questions = [
        "What is the main topic of this document?",
        "Can you summarize the key points?",
        "What are the important details mentioned?",
        "What conclusions can be drawn from this document?"
    ]
    
    for question in questions:
        test_query(question)
        time.sleep(1)  # Small delay between queries

if __name__ == "__main__":
    main()
