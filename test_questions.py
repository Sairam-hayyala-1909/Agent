import requests
import json

# Test multiple questions
questions = [
    "What are the key areas of AI?",
    "What applications of AI are discussed?",
    "What challenges does AI face?",
    "What is the main topic of this document?",
    "What is the future of AI?"
]

print("🧪 Testing Enhanced RAG Application")
print("=" * 50)

# Initialize models
print("1. Initializing models...")
response = requests.post("http://localhost:5000/initialize")
print(f"   Status: {response.json()['status']}")

# Upload PDF
print("\n2. Uploading PDF...")
with open("sample.pdf", "rb") as file:
    files = {"file": file}
    response = requests.post("http://localhost:5000/upload_pdf", files=files)
    print(f"   Status: {response.json()['status']}")

# Test each question
print("\n3. Testing questions...")
for i, question in enumerate(questions, 1):
    print(f"\n   Question {i}: {question}")
    
    data = {"question": question}
    response = requests.post("http://localhost:5000/query", json=data)
    
    if response.status_code == 200:
        result = response.json()["result"]
        answer = result["answer"]
        print(f"   ✅ Answer: {answer[:200]}...")
        print(f"   📊 Context length: {result['context_length']} characters")
    else:
        print(f"   ❌ Error: {response.json()}")

print("\n🎉 All tests completed!")
