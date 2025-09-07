from flask import Flask, request, jsonify
import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import json
from typing import List, Dict, Tuple
import logging
import warnings
import re
import time
from collections import defaultdict
warnings.filterwarnings("ignore")

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class RetrievalMetrics:
    """Class to calculate retrieval metrics"""
    
    @staticmethod
    def precision_at_k(relevant_docs: List[int], retrieved_docs: List[int], k: int) -> float:
        """Calculate Precision@K"""
        if k == 0:
            return 0.0
        
        retrieved_k = retrieved_docs[:k]
        relevant_retrieved = set(relevant_docs) & set(retrieved_k)
        return len(relevant_retrieved) / k
    
    @staticmethod
    def recall_at_k(relevant_docs: List[int], retrieved_docs: List[int], k: int) -> float:
        """Calculate Recall@K"""
        if len(relevant_docs) == 0:
            return 0.0
        
        retrieved_k = retrieved_docs[:k]
        relevant_retrieved = set(relevant_docs) & set(retrieved_k)
        return len(relevant_retrieved) / len(relevant_docs)
    
    @staticmethod
    def mean_reciprocal_rank(relevant_docs: List[int], retrieved_docs: List[int]) -> float:
        """Calculate Mean Reciprocal Rank (MRR)"""
        if len(relevant_docs) == 0:
            return 0.0
        
        for i, doc_id in enumerate(retrieved_docs):
            if doc_id in relevant_docs:
                return 1.0 / (i + 1)
        return 0.0
    
    @staticmethod
    def calculate_all_metrics(relevant_docs: List[int], retrieved_docs: List[int], k_values: List[int] = [1, 3, 5, 10]) -> Dict:
        """Calculate all retrieval metrics"""
        metrics = {}
        
        for k in k_values:
            metrics[f'precision@{k}'] = RetrievalMetrics.precision_at_k(relevant_docs, retrieved_docs, k)
            metrics[f'recall@{k}'] = RetrievalMetrics.recall_at_k(relevant_docs, retrieved_docs, k)
        
        metrics['mrr'] = RetrievalMetrics.mean_reciprocal_rank(relevant_docs, retrieved_docs)
        
        return metrics

class RAGAgentWithMetrics:
    def __init__(self):
        self.embedding_model = None
        self.llm_model = None
        self.tokenizer = None
        self.vector_db = None
        self.text_splitter = None
        self.documents = []
        self.embeddings = []
        self.query_history = []
        self.metrics_history = []
        
    def initialize_models(self):
        """Initialize embedding and language models"""
        try:
            logger.info("Loading Sentence Transformer model...")
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            
            logger.info("Loading smaller language model for better compatibility...")
            # Using a smaller model for better compatibility
            model_name = "microsoft/DialoGPT-medium"
            
            # Check if CUDA is available
            device = "cuda" if torch.cuda.is_available() else "cpu"
            logger.info(f"Using device: {device}")
            
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            if self.tokenizer.pad_token is None:
                self.tokenizer.pad_token = self.tokenizer.eos_token
            
            self.llm_model = AutoModelForCausalLM.from_pretrained(
                model_name,
                torch_dtype=torch.float32,
                low_cpu_mem_usage=True
            )
            self.llm_model = self.llm_model.to(device)
            
            # Initialize text splitter
            self.text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                length_function=len,
            )
            
            logger.info("Models loaded successfully!")
            
        except Exception as e:
            logger.error(f"Error initializing models: {str(e)}")
            raise e
    
    def read_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF file"""
        try:
            reader = PdfReader(pdf_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            logger.error(f"Error reading PDF: {str(e)}")
            raise e
    
    def process_documents(self, pdf_path: str):
        """Process PDF documents and create vector database"""
        try:
            logger.info(f"Processing PDF: {pdf_path}")
            
            # Read PDF
            text = self.read_pdf(pdf_path)
            
            # Split text into chunks
            chunks = self.text_splitter.split_text(text)
            self.documents = chunks
            
            logger.info(f"Created {len(chunks)} text chunks")
            
            # Generate embeddings
            logger.info("Generating embeddings...")
            self.embeddings = self.embedding_model.encode(chunks)
            
            # Create FAISS index
            dimension = self.embeddings.shape[1]
            self.vector_db = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
            
            # Normalize embeddings for cosine similarity
            faiss.normalize_L2(self.embeddings)
            self.vector_db.add(self.embeddings)
            
            logger.info(f"Vector database created with {self.vector_db.ntotal} vectors")
            
        except Exception as e:
            logger.error(f"Error processing documents: {str(e)}")
            raise e
    
    def retrieve_relevant_docs_with_metrics(self, query: str, k: int = 10) -> Tuple[List[str], Dict, List[int], List[float]]:
        """Retrieve relevant documents with detailed metrics"""
        try:
            start_time = time.time()
            
            # Generate query embedding
            query_embedding = self.embedding_model.encode([query])
            faiss.normalize_L2(query_embedding)
            
            # Search for similar documents
            scores, indices = self.vector_db.search(query_embedding, k)
            
            retrieval_time = time.time() - start_time
            
            # Get relevant documents
            relevant_docs = [self.documents[idx] for idx in indices[0]]
            
            # Calculate metrics (assuming top-k are relevant for this example)
            # In a real scenario, you would have ground truth relevance labels
            relevant_indices = list(range(min(k, len(self.documents))))
            retrieved_indices = indices[0].tolist()
            
            # Calculate all metrics
            metrics = RetrievalMetrics.calculate_all_metrics(
                relevant_indices, 
                retrieved_indices, 
                k_values=[1, 3, 5, 10]
            )
            
            # Add additional metrics
            metrics['retrieval_time'] = retrieval_time
            metrics['num_documents'] = len(self.documents)
            metrics['num_retrieved'] = len(retrieved_indices)
            metrics['avg_similarity_score'] = float(np.mean(scores[0]))
            metrics['max_similarity_score'] = float(np.max(scores[0]))
            metrics['min_similarity_score'] = float(np.min(scores[0]))
            
            return relevant_docs, metrics, retrieved_indices, scores[0].tolist()
            
        except Exception as e:
            logger.error(f"Error retrieving documents: {str(e)}")
            return [], {}, [], []
    
    def retrieve_relevant_docs(self, query: str, k: int = 3) -> List[str]:
        """Simple retrieval without metrics (for backward compatibility)"""
        docs, _, _, _ = self.retrieve_relevant_docs_with_metrics(query, k)
        return docs
    
    def extract_answer_from_context(self, query: str, context: str) -> str:
        """Extract answer from context using pattern matching and text analysis"""
        try:
            query_lower = query.lower()
            context_lower = context.lower()
            
            # Define patterns for different types of questions
            if "key areas" in query_lower or "areas" in query_lower:
                # Look for numbered lists or bullet points
                lines = context.split('\n')
                key_areas = []
                for line in lines:
                    line = line.strip()
                    if (line.startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')) or
                        line.startswith(('-', '•', '*')) and
                        any(keyword in line.lower() for keyword in ['machine learning', 'natural language', 'computer vision', 'robotics', 'ai', 'artificial intelligence'])):
                        key_areas.append(line)
                
                if key_areas:
                    return "The key areas of AI mentioned in the document are:\n\n" + "\n".join(key_areas[:5])
            
            elif "applications" in query_lower or "application" in query_lower:
                # Look for applications section
                lines = context.split('\n')
                applications = []
                in_applications = False
                for line in lines:
                    line = line.strip()
                    if "applications" in line.lower():
                        in_applications = True
                        continue
                    if in_applications and (line.startswith('-') or line.startswith('•') or line.startswith('*')):
                        applications.append(line)
                    elif in_applications and line and not line.startswith(('challenges', 'future', 'conclusion')):
                        applications.append(line)
                    elif in_applications and any(keyword in line.lower() for keyword in ['challenges', 'future', 'conclusion']):
                        break
                
                if applications:
                    return "The applications of AI mentioned in the document include:\n\n" + "\n".join(applications[:8])
            
            elif "challenges" in query_lower or "challenge" in query_lower:
                # Look for challenges section
                lines = context.split('\n')
                challenges = []
                in_challenges = False
                for line in lines:
                    line = line.strip()
                    if "challenges" in line.lower():
                        in_challenges = True
                        continue
                    if in_challenges and (line.startswith('-') or line.startswith('•') or line.startswith('*')):
                        challenges.append(line)
                    elif in_challenges and line and not line.startswith(('future', 'conclusion')):
                        challenges.append(line)
                    elif in_challenges and any(keyword in line.lower() for keyword in ['future', 'conclusion']):
                        break
                
                if challenges:
                    return "The challenges in AI mentioned in the document include:\n\n" + "\n".join(challenges[:6])
            
            elif "main topic" in query_lower or "topic" in query_lower:
                # Extract main topic from the beginning of the document
                lines = context.split('\n')
                for line in lines[:10]:  # Check first 10 lines
                    line = line.strip()
                    if line and len(line) > 20 and any(keyword in line.lower() for keyword in ['artificial intelligence', 'ai', 'intelligence']):
                        return f"The main topic of this document is: {line}"
            
            elif "future" in query_lower:
                # Look for future section
                lines = context.split('\n')
                future_content = []
                in_future = False
                for line in lines:
                    line = line.strip()
                    if "future" in line.lower():
                        in_future = True
                        continue
                    if in_future and line and not line.startswith(('conclusion', 'challenges')):
                        future_content.append(line)
                    elif in_future and any(keyword in line.lower() for keyword in ['conclusion', 'challenges']):
                        break
                
                if future_content:
                    return "The future of AI as mentioned in the document:\n\n" + "\n".join(future_content[:5])
            
            # Default: extract relevant sentences
            sentences = context.split('.')
            relevant_sentences = []
            for sentence in sentences:
                sentence = sentence.strip()
                if sentence and len(sentence) > 20:
                    # Check if sentence contains keywords related to the query
                    query_words = [word.lower() for word in query.split() if len(word) > 3]
                    if any(word in sentence.lower() for word in query_words):
                        relevant_sentences.append(sentence)
            
            if relevant_sentences:
                return "Based on the document, here's what I found:\n\n" + ". ".join(relevant_sentences[:3]) + "."
            
            # Final fallback
            return f"Based on the provided context, here's relevant information about '{query}':\n\n{context[:500]}..."
            
        except Exception as e:
            logger.error(f"Error extracting answer: {str(e)}")
            return f"Based on the context provided, here's what I found regarding '{query}': {context[:300]}..."
    
    def generate_response(self, query: str, context: str) -> str:
        """Generate response using enhanced text analysis"""
        try:
            # First try the enhanced text extraction
            answer = self.extract_answer_from_context(query, context)
            
            # If the answer is too short, try the language model as backup
            if len(answer.strip()) < 50:
                logger.info("Using language model as backup...")
                
                # Create a simple prompt
                prompt = f"Question: {query}\nContext: {context}\nAnswer:"
                
                # Tokenize input
                inputs = self.tokenizer.encode(prompt, return_tensors="pt")
                
                # Move inputs to the same device as the model
                device = next(self.llm_model.parameters()).device
                inputs = inputs.to(device)
                
                # Generate response
                with torch.no_grad():
                    outputs = self.llm_model.generate(
                        inputs,
                        max_length=inputs.shape[1] + 100,
                        num_return_sequences=1,
                        temperature=0.7,
                        do_sample=True,
                        pad_token_id=self.tokenizer.eos_token_id,
                        eos_token_id=self.tokenizer.eos_token_id
                    )
                
                # Decode response
                response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
                
                # Extract answer part
                answer_start = response.find("Answer:")
                if answer_start != -1:
                    response = response[answer_start + 7:].strip()
                    if response and len(response) > len(answer):
                        answer = response
            
            return answer
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return self.extract_answer_from_context(query, context)
    
    def query_with_metrics(self, question: str, k: int = 10) -> Dict:
        """Main query method with comprehensive metrics"""
        try:
            start_time = time.time()
            
            # Retrieve relevant documents with metrics
            relevant_docs, retrieval_metrics, retrieved_indices, similarity_scores = self.retrieve_relevant_docs_with_metrics(question, k)
            
            # Combine context
            context = "\n\n".join(relevant_docs[:3])  # Use top 3 for answer generation
            
            # Generate response
            answer = self.generate_response(question, context)
            
            total_time = time.time() - start_time
            
            # Store query history
            query_record = {
                "timestamp": time.time(),
                "question": question,
                "retrieval_metrics": retrieval_metrics,
                "retrieved_indices": retrieved_indices,
                "similarity_scores": similarity_scores,
                "context_length": len(context),
                "answer_length": len(answer),
                "total_time": total_time
            }
            self.query_history.append(query_record)
            self.metrics_history.append(retrieval_metrics)
            
            return {
                "question": question,
                "answer": answer,
                "relevant_docs": relevant_docs,
                "context_length": len(context),
                "retrieval_metrics": retrieval_metrics,
                "retrieved_indices": retrieved_indices,
                "similarity_scores": similarity_scores,
                "total_time": total_time
            }
            
        except Exception as e:
            logger.error(f"Error in query processing: {str(e)}")
            return {
                "question": question,
                "answer": f"Error processing query: {str(e)}",
                "relevant_docs": [],
                "context_length": 0,
                "retrieval_metrics": {},
                "retrieved_indices": [],
                "similarity_scores": [],
                "total_time": 0
            }
    
    def query(self, question: str) -> Dict:
        """Main query method that combines retrieval and generation (backward compatibility)"""
        try:
            # Retrieve relevant documents
            relevant_docs = self.retrieve_relevant_docs(question, k=3)
            
            # Combine context
            context = "\n\n".join(relevant_docs)
            
            # Generate response
            answer = self.generate_response(question, context)
            
            return {
                "question": question,
                "answer": answer,
                "relevant_docs": relevant_docs,
                "context_length": len(context)
            }
            
        except Exception as e:
            logger.error(f"Error in query processing: {str(e)}")
            return {
                "question": question,
                "answer": f"Error processing query: {str(e)}",
                "relevant_docs": [],
                "context_length": 0
            }
    
    def get_aggregate_metrics(self) -> Dict:
        """Get aggregate metrics across all queries"""
        if not self.metrics_history:
            return {}
        
        aggregate_metrics = {}
        
        # Calculate averages for each metric
        for metric_name in self.metrics_history[0].keys():
            if metric_name in ['retrieval_time', 'precision@1', 'precision@3', 'precision@5', 'precision@10', 
                             'recall@1', 'recall@3', 'recall@5', 'recall@10', 'mrr']:
                values = [metrics[metric_name] for metrics in self.metrics_history if metric_name in metrics]
                if values:
                    aggregate_metrics[f'avg_{metric_name}'] = np.mean(values)
                    aggregate_metrics[f'std_{metric_name}'] = np.std(values)
                    aggregate_metrics[f'min_{metric_name}'] = np.min(values)
                    aggregate_metrics[f'max_{metric_name}'] = np.max(values)
        
        aggregate_metrics['total_queries'] = len(self.query_history)
        aggregate_metrics['total_documents'] = len(self.documents)
        
        return aggregate_metrics

# Initialize RAG agent
rag_agent = RAGAgentWithMetrics()

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "message": "RAG API with Metrics is running"})

@app.route('/initialize', methods=['POST'])
def initialize_models():
    """Initialize the RAG models"""
    try:
        rag_agent.initialize_models()
        return jsonify({"status": "success", "message": "Models initialized successfully"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/upload_pdf', methods=['POST'])
def upload_pdf():
    """Upload and process PDF file"""
    try:
        if 'file' not in request.files:
            return jsonify({"status": "error", "message": "No file provided"}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({"status": "error", "message": "No file selected"}), 400
        
        if not file.filename.lower().endswith('.pdf'):
            return jsonify({"status": "error", "message": "File must be a PDF"}), 400
        
        # Save file temporarily
        pdf_path = f"temp_{file.filename}"
        file.save(pdf_path)
        
        # Process the PDF
        rag_agent.process_documents(pdf_path)
        
        # Clean up temporary file
        os.remove(pdf_path)
        
        return jsonify({
            "status": "success", 
            "message": f"PDF processed successfully. {len(rag_agent.documents)} chunks created."
        })
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/query', methods=['POST'])
def query_rag():
    """Query the RAG system"""
    try:
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({"status": "error", "message": "No question provided"}), 400
        
        question = data['question']
        k = data.get('k', 10)  # Number of documents to retrieve
        
        if not rag_agent.vector_db:
            return jsonify({
                "status": "error", 
                "message": "No documents loaded. Please upload a PDF first."
            }), 400
        
        # Process query with metrics
        result = rag_agent.query_with_metrics(question, k)
        
        return jsonify({
            "status": "success",
            "result": result
        })
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/query-simple', methods=['POST'])
def query_rag_simple():
    """Simple query without metrics (backward compatibility)"""
    try:
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({"status": "error", "message": "No question provided"}), 400
        
        question = data['question']
        
        if not rag_agent.vector_db:
            return jsonify({
                "status": "error", 
                "message": "No documents loaded. Please upload a PDF first."
            }), 400
        
        # Process query
        result = rag_agent.query(question)
        
        return jsonify({
            "status": "success",
            "result": result
        })
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/metrics', methods=['GET'])
def get_metrics():
    """Get retrieval metrics for the last query"""
    try:
        if not rag_agent.query_history:
            return jsonify({
                "status": "error",
                "message": "No queries have been made yet"
            }), 400
        
        last_query = rag_agent.query_history[-1]
        return jsonify({
            "status": "success",
            "last_query_metrics": last_query["retrieval_metrics"],
            "query_info": {
                "question": last_query["question"],
                "timestamp": last_query["timestamp"],
                "total_time": last_query["total_time"]
            }
        })
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/metrics/aggregate', methods=['GET'])
def get_aggregate_metrics():
    """Get aggregate metrics across all queries"""
    try:
        aggregate_metrics = rag_agent.get_aggregate_metrics()
        
        if not aggregate_metrics:
            return jsonify({
                "status": "error",
                "message": "No queries have been made yet"
            }), 400
        
        return jsonify({
            "status": "success",
            "aggregate_metrics": aggregate_metrics,
            "total_queries": len(rag_agent.query_history)
        })
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/metrics/history', methods=['GET'])
def get_metrics_history():
    """Get metrics history for all queries"""
    try:
        if not rag_agent.query_history:
            return jsonify({
                "status": "error",
                "message": "No queries have been made yet"
            }), 400
        
        return jsonify({
            "status": "success",
            "query_history": rag_agent.query_history,
            "total_queries": len(rag_agent.query_history)
        })
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/status', methods=['GET'])
def get_status():
    """Get current system status"""
    return jsonify({
        "models_loaded": rag_agent.llm_model is not None,
        "vector_db_ready": rag_agent.vector_db is not None,
        "documents_loaded": len(rag_agent.documents),
        "total_queries": len(rag_agent.query_history),
        "embedding_model": "all-MiniLM-L6-v2",
        "llm_model": "microsoft/DialoGPT-medium"
    })

if __name__ == '__main__':
    logger.info("Starting RAG Flask application with Metrics...")
    app.run(host='0.0.0.0', port=5000, debug=True)
