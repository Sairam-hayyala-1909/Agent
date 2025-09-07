import requests
import json
import time

def test_metrics_api():
    """Test the RAG application with metrics"""
    
    base_url = "http://localhost:5000"
    
    print("🧪 Testing RAG Application with Retrieval Metrics")
    print("=" * 60)
    
    # Test questions for different scenarios
    test_questions = [
        "What are the key areas of AI?",
        "What applications of AI are discussed?",
        "What challenges does AI face?",
        "What is the main topic of this document?",
        "What is the future of AI?"
    ]
    
    try:
        # Step 1: Initialize models
        print("1. Initializing models...")
        response = requests.post(f"{base_url}/initialize")
        if response.status_code == 200:
            print("   ✅ Models initialized successfully!")
        else:
            print(f"   ❌ Error: {response.json()}")
            return
        
        # Step 2: Upload PDF
        print("\n2. Uploading PDF...")
        with open("sample.pdf", "rb") as file:
            files = {"file": file}
            response = requests.post(f"{base_url}/upload_pdf", files=files)
        
        if response.status_code == 200:
            print("   ✅ PDF uploaded successfully!")
        else:
            print(f"   ❌ Error: {response.json()}")
            return
        
        # Step 3: Test queries with metrics
        print("\n3. Testing queries with retrieval metrics...")
        
        for i, question in enumerate(test_questions, 1):
            print(f"\n   Query {i}: {question}")
            
            # Query with metrics
            data = {"question": question, "k": 10}
            response = requests.post(f"{base_url}/query", json=data)
            
            if response.status_code == 200:
                result = response.json()["result"]
                
                print(f"   ✅ Answer: {result['answer'][:100]}...")
                print(f"   📊 Context length: {result['context_length']} characters")
                print(f"   ⏱️  Total time: {result['total_time']:.3f} seconds")
                
                # Display retrieval metrics
                metrics = result['retrieval_metrics']
                print(f"   📈 Retrieval Metrics:")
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
                
            else:
                print(f"   ❌ Error: {response.json()}")
            
            time.sleep(1)  # Small delay between queries
        
        # Step 4: Get aggregate metrics
        print("\n4. Getting aggregate metrics...")
        response = requests.get(f"{base_url}/metrics/aggregate")
        
        if response.status_code == 200:
            aggregate = response.json()["aggregate_metrics"]
            print("   📊 Aggregate Metrics:")
            print(f"      Total queries: {aggregate['total_queries']}")
            print(f"      Total documents: {aggregate['total_documents']}")
            print(f"      Average Precision@1: {aggregate['avg_precision@1']:.3f}")
            print(f"      Average Precision@3: {aggregate['avg_precision@3']:.3f}")
            print(f"      Average Precision@5: {aggregate['avg_precision@5']:.3f}")
            print(f"      Average Recall@1: {aggregate['avg_recall@1']:.3f}")
            print(f"      Average Recall@3: {aggregate['avg_recall@3']:.3f}")
            print(f"      Average Recall@5: {aggregate['avg_recall@5']:.3f}")
            print(f"      Average MRR: {aggregate['avg_mrr']:.3f}")
            print(f"      Average retrieval time: {aggregate['avg_retrieval_time']:.3f}s")
        else:
            print(f"   ❌ Error: {response.json()}")
        
        # Step 5: Get metrics history
        print("\n5. Getting metrics history...")
        response = requests.get(f"{base_url}/metrics/history")
        
        if response.status_code == 200:
            history = response.json()["query_history"]
            print(f"   📚 Metrics history: {len(history)} queries recorded")
            
            # Show summary of each query
            for i, query_record in enumerate(history, 1):
                print(f"      Query {i}: {query_record['question'][:50]}...")
                print(f"         Precision@3: {query_record['retrieval_metrics']['precision@3']:.3f}")
                print(f"         Recall@3: {query_record['retrieval_metrics']['recall@3']:.3f}")
                print(f"         MRR: {query_record['retrieval_metrics']['mrr']:.3f}")
        else:
            print(f"   ❌ Error: {response.json()}")
        
        # Step 6: Test different k values
        print("\n6. Testing different k values...")
        test_k_values = [1, 3, 5, 10]
        
        for k in test_k_values:
            print(f"\n   Testing with k={k}:")
            data = {"question": "What are the key areas of AI?", "k": k}
            response = requests.post(f"{base_url}/query", json=data)
            
            if response.status_code == 200:
                result = response.json()["result"]
                metrics = result['retrieval_metrics']
                print(f"      Retrieved {len(result['retrieved_indices'])} documents")
                print(f"      Precision@{k}: {metrics[f'precision@{k}']:.3f}")
                print(f"      Recall@{k}: {metrics[f'recall@{k}']:.3f}")
                print(f"      Avg similarity: {metrics['avg_similarity_score']:.3f}")
            else:
                print(f"      ❌ Error: {response.json()}")
        
        print("\n🎉 Metrics testing completed successfully!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API. Make sure the server is running.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def test_specific_metrics():
    """Test specific metric calculations"""
    print("\n🔬 Testing Specific Metric Calculations")
    print("=" * 50)
    
    # Test data
    relevant_docs = [0, 1, 2, 3, 4]  # Ground truth relevant documents
    retrieved_docs = [0, 5, 1, 6, 2, 7, 3, 8, 4, 9]  # Retrieved documents in order
    
    # Import the metrics class
    import sys
    sys.path.append('.')
    from app_with_metrics import RetrievalMetrics
    
    # Test different k values
    k_values = [1, 3, 5, 10]
    
    for k in k_values:
        precision = RetrievalMetrics.precision_at_k(relevant_docs, retrieved_docs, k)
        recall = RetrievalMetrics.recall_at_k(relevant_docs, retrieved_docs, k)
        mrr = RetrievalMetrics.mean_reciprocal_rank(relevant_docs, retrieved_docs)
        
        print(f"k={k}:")
        print(f"  Precision@{k}: {precision:.3f}")
        print(f"  Recall@{k}: {recall:.3f}")
        print(f"  MRR: {mrr:.3f}")
        print()

if __name__ == "__main__":
    test_metrics_api()
    test_specific_metrics()
