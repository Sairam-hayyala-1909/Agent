import requests
import sys
import json
import time

def main():
    """Main function to handle API calls and question processing with metrics"""
    
    # Get API URL and question from command line arguments or use defaults
    if len(sys.argv) >= 3:
        api_url = sys.argv[1]
        question = sys.argv[2]
        k = int(sys.argv[3]) if len(sys.argv) >= 4 else 10
    else:
        # Default values
        api_url = "http://localhost:5000"
        question = "What are the conclusion?"
        k = 10
        print(f"Using default API URL: {api_url}")
        print(f"Using default question: {question}")
        print(f"Using default k: {k}")
        print("Usage: python output_file_with_metrics.py <API_URL> <QUESTION> [K]")
        print("Example: python output_file_with_metrics.py http://localhost:5000 'What is machine learning?' 5")
        print("-" * 60)
    
    try:
        print(f"🔗 API URL: {api_url}")
        print(f"❓ Question: {question}")
        print(f"📊 Retrieval k: {k}")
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
        
        # Step 3: Query documents with metrics
        print(f"\n3. Querying with metrics: '{question}'")
        data = {"question": question, "k": k}
        response = requests.post(f"{api_url}/query", json=data)
        query_result = response.json()
        
        if query_result['status'] == 'success':
            result = query_result['result']
            
            print(f"   ✅ Answer: {result['answer']}")
            print(f"   📊 Context length: {result['context_length']} characters")
            print(f"   📄 Relevant docs: {len(result['relevant_docs'])} chunks")
            print(f"   ⏱️  Total time: {result['total_time']:.3f} seconds")
            
            # Display detailed retrieval metrics
            metrics = result['retrieval_metrics']
            print(f"\n   📈 Retrieval Metrics:")
            print(f"      Precision@1: {metrics['precision@1']:.3f}")
            print(f"      Precision@3: {metrics['precision@3']:.3f}")
            print(f"      Precision@5: {metrics['precision@5']:.3f}")
            print(f"      Precision@10: {metrics['precision@10']:.3f}")
            print(f"      Recall@1: {metrics['recall@1']:.3f}")
            print(f"      Recall@3: {metrics['recall@3']:.3f}")
            print(f"      Recall@5: {metrics['recall@5']:.3f}")
            print(f"      Recall@10: {metrics['recall@10']:.3f}")
            print(f"      MRR: {metrics['mrr']:.3f}")
            print(f"      Retrieval time: {metrics['retrieval_time']:.3f}s")
            print(f"      Avg similarity: {metrics['avg_similarity_score']:.3f}")
            print(f"      Max similarity: {metrics['max_similarity_score']:.3f}")
            print(f"      Min similarity: {metrics['min_similarity_score']:.3f}")
            
            # Display retrieved document indices and scores
            print(f"\n   📋 Retrieved Documents:")
            for i, (idx, score) in enumerate(zip(result['retrieved_indices'], result['similarity_scores'])):
                print(f"      {i+1}. Document {idx}: {score:.3f}")
            
            # Get aggregate metrics
            print(f"\n4. Getting aggregate metrics...")
            agg_response = requests.get(f"{api_url}/metrics/aggregate")
            if agg_response.status_code == 200:
                aggregate = agg_response.json()["aggregate_metrics"]
                print(f"   📊 Aggregate Metrics:")
                print(f"      Total queries: {aggregate['total_queries']}")
                print(f"      Total documents: {aggregate['total_documents']}")
                print(f"      Average Precision@3: {aggregate['avg_precision@3']:.3f}")
                print(f"      Average Recall@3: {aggregate['avg_recall@3']:.3f}")
                print(f"      Average MRR: {aggregate['avg_mrr']:.3f}")
                print(f"      Average retrieval time: {aggregate['avg_retrieval_time']:.3f}s")
            
            # Return the response for programmatic use
            return {
                "status": "success",
                "question": result['question'],
                "answer": result['answer'],
                "context_length": result['context_length'],
                "relevant_docs_count": len(result['relevant_docs']),
                "retrieval_metrics": metrics,
                "retrieved_indices": result['retrieved_indices'],
                "similarity_scores": result['similarity_scores'],
                "total_time": result['total_time']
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

def test_multiple_questions():
    """Test multiple questions with metrics"""
    print("\n🧪 Testing Multiple Questions with Metrics")
    print("=" * 60)
    
    questions = [
        "What are the key areas of AI?",
        "What applications of AI are discussed?",
        "What challenges does AI face?",
        "What is the main topic of this document?",
        "What is the future of AI?"
    ]
    
    api_url = "http://localhost:5000"
    k = 10
    
    try:
        # Initialize models
        print("1. Initializing models...")
        response = requests.post(f"{api_url}/initialize")
        if response.status_code != 200:
            print(f"   ❌ Error: {response.json()}")
            return
        print("   ✅ Models initialized!")
        
        # Upload PDF
        print("\n2. Uploading PDF...")
        with open("sample.pdf", "rb") as file:
            files = {"file": file}
            response = requests.post(f"{api_url}/upload_pdf", files=files)
        if response.status_code != 200:
            print(f"   ❌ Error: {response.json()}")
            return
        print("   ✅ PDF uploaded!")
        
        # Test each question
        print(f"\n3. Testing {len(questions)} questions...")
        
        for i, question in enumerate(questions, 1):
            print(f"\n   Question {i}: {question}")
            
            data = {"question": question, "k": k}
            response = requests.post(f"{api_url}/query", json=data)
            
            if response.status_code == 200:
                result = response.json()["result"]
                metrics = result['retrieval_metrics']
                
                print(f"   ✅ Answer: {result['answer'][:100]}...")
                print(f"   📈 Metrics: P@3={metrics['precision@3']:.3f}, R@3={metrics['recall@3']:.3f}, MRR={metrics['mrr']:.3f}")
                print(f"   ⏱️  Time: {result['total_time']:.3f}s")
            else:
                print(f"   ❌ Error: {response.json()}")
        
        # Get final aggregate metrics
        print(f"\n4. Final aggregate metrics...")
        response = requests.get(f"{api_url}/metrics/aggregate")
        if response.status_code == 200:
            aggregate = response.json()["aggregate_metrics"]
            print(f"   📊 Final Results:")
            print(f"      Total queries: {aggregate['total_queries']}")
            print(f"      Avg Precision@3: {aggregate['avg_precision@3']:.3f}")
            print(f"      Avg Recall@3: {aggregate['avg_recall@3']:.3f}")
            print(f"      Avg MRR: {aggregate['avg_mrr']:.3f}")
            print(f"      Avg retrieval time: {aggregate['avg_retrieval_time']:.3f}s")
        
        print("\n🎉 Multi-question testing completed!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test-multiple":
        test_multiple_questions()
    else:
        result = main()
        
        # Print final result in JSON format for easy parsing
        print("\n" + "=" * 60)
        print("📋 FINAL RESULT:")
        print(json.dumps(result, indent=2))
