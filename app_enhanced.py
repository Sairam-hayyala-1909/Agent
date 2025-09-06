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
from typing import List, Dict
import logging
import warnings
import re
warnings.filterwarnings("ignore")

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class RAGAgent:
    def __init__(self):
        self.embedding_model = None
        self.llm_model = None
        self.tokenizer = None
        self.vector_db = None
        self.text_splitter = None
        self.documents = []
        self.embeddings = []
        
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
    
    def retrieve_relevant_docs(self, query: str, k: int = 3) -> List[str]:
        """Retrieve relevant documents for a query"""
        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode([query])
            faiss.normalize_L2(query_embedding)
            
            # Search for similar documents
            scores, indices = self.vector_db.search(query_embedding, k)
            
            # Return relevant documents
            relevant_docs = [self.documents[idx] for idx in indices[0]]
            return relevant_docs
            
        except Exception as e:
            logger.error(f"Error retrieving documents: {str(e)}")
            return []
    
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
    
    def query(self, question: str) -> Dict:
        """Main query method that combines retrieval and generation"""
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

# Initialize RAG agent
rag_agent = RAGAgent()

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "message": "RAG API is running"})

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

@app.route('/status', methods=['GET'])
def get_status():
    """Get current system status"""
    return jsonify({
        "models_loaded": rag_agent.llm_model is not None,
        "vector_db_ready": rag_agent.vector_db is not None,
        "documents_loaded": len(rag_agent.documents),
        "embedding_model": "all-MiniLM-L6-v2",
        "llm_model": "microsoft/DialoGPT-medium"
    })

if __name__ == '__main__':
    logger.info("Starting Enhanced RAG Flask application...")
    app.run(host='0.0.0.0', port=5000, debug=True)
