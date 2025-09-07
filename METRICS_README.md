# 📊 RAG Application with Retrieval Metrics

This enhanced version of the RAG application includes comprehensive retrieval metrics to evaluate the performance of the document retrieval system.

## 🎯 **Retrieval Metrics Implemented**

### **1. Precision@K**
- **Definition**: Fraction of retrieved documents that are relevant
- **Formula**: `Precision@K = |Relevant ∩ Retrieved_K| / K`
- **Range**: 0.0 to 1.0 (higher is better)
- **Values**: Calculated for K = 1, 3, 5, 10

### **2. Recall@K**
- **Definition**: Fraction of relevant documents that are retrieved
- **Formula**: `Recall@K = |Relevant ∩ Retrieved_K| / |Relevant|`
- **Range**: 0.0 to 1.0 (higher is better)
- **Values**: Calculated for K = 1, 3, 5, 10

### **3. MRR (Mean Reciprocal Rank)**
- **Definition**: Average of reciprocal ranks of first relevant document
- **Formula**: `MRR = 1 / rank_of_first_relevant_document`
- **Range**: 0.0 to 1.0 (higher is better)
- **Use Case**: Measures how quickly relevant documents are found

## 🚀 **New Files Created**

### **1. `app_with_metrics.py`**
- Enhanced RAG application with comprehensive metrics
- New endpoints for metrics retrieval
- Detailed retrieval analysis

### **2. `test_metrics.py`**
- Comprehensive testing script for metrics
- Tests different K values
- Validates metric calculations

### **3. `output_file_with_metrics.py`**
- Enhanced test client with metrics display
- Command-line interface for metrics testing
- Detailed output formatting

## 📋 **New API Endpoints**

### **1. Enhanced Query Endpoint**
```bash
POST /query
Content-Type: application/json
Body: {
    "question": "Your question",
    "k": 10  # Number of documents to retrieve
}
```

**Response includes:**
- Answer
- Retrieval metrics (Precision@K, Recall@K, MRR)
- Retrieved document indices
- Similarity scores
- Timing information

### **2. Metrics Endpoint**
```bash
GET /metrics
```
Returns metrics for the last query.

### **3. Aggregate Metrics Endpoint**
```bash
GET /metrics/aggregate
```
Returns aggregate metrics across all queries.

### **4. Metrics History Endpoint**
```bash
GET /metrics/history
```
Returns complete metrics history for all queries.

## 🎮 **Usage Examples**

### **1. Start Application with Metrics**
```bash
# Using Makefile
make start-metrics

# Using Batch
setup.bat start-metrics

# Using PowerShell
.\setup.ps1 start-metrics

# Manual start
python app_with_metrics.py
```

### **2. Test with Metrics**
```bash
# Using Makefile
make test-metrics

# Using Batch
setup.bat test-metrics

# Using PowerShell
.\setup.ps1 test-metrics

# Manual test
python output_file_with_metrics.py
```

### **3. Detailed Metrics Testing**
```bash
# Using Makefile
make test-metrics-detailed

# Manual test
python test_metrics.py
```

### **4. Custom Query with Metrics**
```bash
# Test with custom question and k value
python output_file_with_metrics.py http://localhost:5000 "What is machine learning?" 5

# Test multiple questions
python output_file_with_metrics.py test-multiple
```

## 📊 **Metrics Output Example**

```json
{
  "retrieval_metrics": {
    "precision@1": 1.0,
    "precision@3": 0.667,
    "precision@5": 0.6,
    "precision@10": 0.5,
    "recall@1": 0.2,
    "recall@3": 0.4,
    "recall@5": 0.6,
    "recall@10": 1.0,
    "mrr": 1.0,
    "retrieval_time": 0.045,
    "num_documents": 3,
    "num_retrieved": 10,
    "avg_similarity_score": 0.234,
    "max_similarity_score": 0.456,
    "min_similarity_score": 0.123
  }
}
```

## 🔧 **Metric Calculations**

### **Precision@K Calculation**
```python
def precision_at_k(relevant_docs, retrieved_docs, k):
    retrieved_k = retrieved_docs[:k]
    relevant_retrieved = set(relevant_docs) & set(retrieved_k)
    return len(relevant_retrieved) / k
```

### **Recall@K Calculation**
```python
def recall_at_k(relevant_docs, retrieved_docs, k):
    retrieved_k = retrieved_docs[:k]
    relevant_retrieved = set(relevant_docs) & set(retrieved_k)
    return len(relevant_retrieved) / len(relevant_docs)
```

### **MRR Calculation**
```python
def mean_reciprocal_rank(relevant_docs, retrieved_docs):
    for i, doc_id in enumerate(retrieved_docs):
        if doc_id in relevant_docs:
            return 1.0 / (i + 1)
    return 0.0
```

## 📈 **Aggregate Metrics**

The system tracks aggregate metrics across all queries:

- **Average Precision@K**: Mean precision across all queries
- **Average Recall@K**: Mean recall across all queries
- **Average MRR**: Mean reciprocal rank across all queries
- **Standard Deviation**: Variability in metrics
- **Min/Max Values**: Range of metric values
- **Total Queries**: Number of queries processed

## 🎯 **Performance Benchmarks**

### **Expected Performance Ranges**
- **Precision@3**: 0.6 - 0.9 (good retrieval)
- **Recall@3**: 0.4 - 0.8 (good coverage)
- **MRR**: 0.7 - 1.0 (good ranking)
- **Retrieval Time**: < 0.1s (fast retrieval)

### **Optimization Tips**
1. **Adjust K values** based on your use case
2. **Monitor retrieval time** for performance
3. **Analyze similarity scores** for quality
4. **Track aggregate metrics** over time

## 🧪 **Testing Scenarios**

### **1. Single Query Testing**
```bash
python output_file_with_metrics.py http://localhost:5000 "What are the key areas of AI?" 10
```

### **2. Multiple Query Testing**
```bash
python output_file_with_metrics.py test-multiple
```

### **3. Different K Values**
```bash
# Test with k=1
python output_file_with_metrics.py http://localhost:5000 "What is AI?" 1

# Test with k=5
python output_file_with_metrics.py http://localhost:5000 "What is AI?" 5

# Test with k=10
python output_file_with_metrics.py http://localhost:5000 "What is AI?" 10
```

## 📊 **Metrics Dashboard**

The application provides a comprehensive metrics dashboard through API endpoints:

### **Real-time Metrics**
- Current query metrics
- Retrieval performance
- Timing information

### **Historical Metrics**
- Query history
- Performance trends
- Aggregate statistics

### **Comparative Analysis**
- Different K values
- Query types
- Performance over time

## 🚀 **Production Deployment**

### **Metrics Monitoring**
```bash
# Start with metrics enabled
python app_with_metrics.py

# Monitor metrics endpoint
curl http://localhost:5000/metrics/aggregate
```

### **Performance Optimization**
1. **Monitor retrieval time**
2. **Track precision/recall trends**
3. **Optimize K values**
4. **Analyze similarity thresholds**

## 🎉 **Benefits of Metrics**

1. **Performance Evaluation**: Measure retrieval quality
2. **Optimization**: Identify improvement areas
3. **Monitoring**: Track system performance
4. **Comparison**: Evaluate different configurations
5. **Debugging**: Identify retrieval issues

The metrics system provides comprehensive insights into your RAG application's retrieval performance! 📊🚀
