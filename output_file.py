import requests
import sys
import json

def main():
    """Main function to handle API calls and question processing"""
    
    # Get API URL and question from command line arguments or use defaults
    if len(sys.argv) >= 3:
        api_url = sys.argv[1]
        question = sys.argv[2]
    else:
        # Default values
        api_url = "http://localhost:5000"
        question = "What are the conclusion?"
        print(f"Using default API URL: {api_url}")
        print(f"Using default question: {question}")
        print("Usage: python output_file.py <API_URL> <QUESTION>")
        print("Example: python output_file.py http://localhost:5000 'What is machine learning?'")
        print("-" * 60)
    
    try:
        print(f"🔗 API URL: {api_url}")
        print(f"❓ Question: {question}")
        print("-" * 60)
        
        # Step 1: Initialize models
        print("1. Initializing models...")
        response = requests.post(f"{api_url}/initialize")
        init_result = response.json()
        print(f"   Status: {init_result['status']}")
        if init_result['status'] != 'success':
            print(f"   Error: {init_result['message']}")
            return
        print("   ✅ Models initialized successfully!")
        
        # Step 2: Upload PDF
        print("\n2. Uploading PDF...")
        with open("sample.pdf", "rb") as file:
            files = {"file": file}
            response = requests.post(f"{api_url}/upload_pdf", files=files)
            upload_result = response.json()
            print(f"   Status: {upload_result['status']}")
            if upload_result['status'] != 'success':
                print(f"   Error: {upload_result['message']}")
                return
            print(f"   ✅ {upload_result['message']}")
        
        # Step 3: Query documents
        print(f"\n3. Querying: '{question}'")
        data = {"question": question}
        response = requests.post(f"{api_url}/query", json=data)
        query_result = response.json()
        
        if query_result['status'] == 'success':
            result = query_result['result']
            print(f"   ✅ Answer: {result['answer']}")
            print(f"   📊 Context length: {result['context_length']} characters")
            print(f"   📄 Relevant docs: {len(result['relevant_docs'])} chunks")
            
            # Return the response for programmatic use
            return {
                "status": "success",
                "question": result['question'],
                "answer": result['answer'],
                "context_length": result['context_length'],
                "relevant_docs_count": len(result['relevant_docs'])
            }
        else:
            print(f"   ❌ Error: {query_result['message']}")
            return {"status": "error", "message": query_result['message']}
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API. Make sure the server is running.")
        return {"status": "error", "message": "Connection failed"}
    except FileNotFoundError:
        print("❌ Error: sample.pdf not found. Please make sure the file exists.")
        return {"status": "error", "message": "PDF file not found"}
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    result = main()
    
    # Print final result in JSON format for easy parsing
    print("\n" + "=" * 60)
    print("📋 FINAL RESULT:")
    print(json.dumps(result, indent=2))