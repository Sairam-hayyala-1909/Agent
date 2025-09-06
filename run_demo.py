#!/usr/bin/env python3
"""
Demo script to run the RAG application with sample data
"""

import requests
import time
import json
import os

def main():
    print("🚀 RAG Application Demo")
    print("=" * 50)
    
    base_url = "http://localhost:5000"
    
    # Test health
    print("1. Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"   ✅ Health check: {response.json()}")
    except Exception as e:
        print(f"   ❌ Health check failed: {e}")
        return
    
    # Initialize models
    print("\n2. Initializing models...")
    try:
        response = requests.post(f"{base_url}/initialize")
        if response.status_code == 200:
            print("   ✅ Models initialized successfully!")
        else:
            print(f"   ❌ Model initialization failed: {response.json()}")
            return
    except Exception as e:
        print(f"   ❌ Model initialization error: {e}")
        return
    
    # Check status
    print("\n3. Checking system status...")
    try:
        response = requests.get(f"{base_url}/status")
        status = response.json()
        print(f"   📊 Status: {json.dumps(status, indent=2)}")
    except Exception as e:
        print(f"   ❌ Status check failed: {e}")
    
    # Upload sample PDF
    print("\n4. Uploading sample PDF...")
    try:
        if os.path.exists("sample.pdf"):
            with open("sample.pdf", "rb") as file:
                files = {"file": file}
                response = requests.post(f"{base_url}/upload_pdf", files=files)
            
            if response.status_code == 200:
                print("   ✅ PDF uploaded successfully!")
                print(f"   📄 {response.json()['message']}")
            else:
                print(f"   ❌ PDF upload failed: {response.json()}")
                return
        else:
            print("   ⚠️  Sample PDF not found. Please create a sample.pdf file first.")
            return
    except Exception as e:
        print(f"   ❌ PDF upload error: {e}")
        return
    
    # Test queries
    print("\n5. Testing queries...")
    questions = [
        "What is the main topic of this document?",
        "What are the key areas of AI mentioned?",
        "What applications of AI are discussed?",
        "What challenges does AI face?",
        "What is the future of AI?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n   Query {i}: {question}")
        try:
            data = {"question": question}
            response = requests.post(
                f"{base_url}/query", 
                json=data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()["result"]
                print(f"   ✅ Answer: {result['answer'][:200]}...")
                print(f"   📊 Context length: {result['context_length']} characters")
            else:
                print(f"   ❌ Query failed: {response.json()}")
        except Exception as e:
            print(f"   ❌ Query error: {e}")
        
        time.sleep(1)  # Small delay between queries
    
    print("\n🎉 Demo completed!")
    print("\nYou can now test the API using:")
    print("  - Postman: http://localhost:5000")
    print("  - Python requests: python test_client.py")
    print("  - cURL commands")

if __name__ == "__main__":
    main()
