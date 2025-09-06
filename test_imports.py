#!/usr/bin/env python3
"""
Test script to verify all imports work correctly
"""

def test_imports():
    """Test all required imports"""
    print("Testing imports...")
    
    try:
        print("1. Testing Flask...")
        from flask import Flask
        print("   ✅ Flask imported successfully")
        
        print("2. Testing FAISS...")
        import faiss
        print("   ✅ FAISS imported successfully")
        
        print("3. Testing Sentence Transformers...")
        from sentence_transformers import SentenceTransformer
        print("   ✅ Sentence Transformers imported successfully")
        
        print("4. Testing Transformers...")
        from transformers import AutoTokenizer, AutoModelForCausalLM
        print("   ✅ Transformers imported successfully")
        
        print("5. Testing PyTorch...")
        import torch
        print(f"   ✅ PyTorch imported successfully (CUDA available: {torch.cuda.is_available()})")
        
        print("6. Testing PyPDF2...")
        from PyPDF2 import PdfReader
        print("   ✅ PyPDF2 imported successfully")
        
        print("7. Testing LangChain...")
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        print("   ✅ LangChain imported successfully")
        
        print("8. Testing NumPy...")
        import numpy as np
        print("   ✅ NumPy imported successfully")
        
        print("\n🎉 All imports successful! The application should work correctly.")
        return True
        
    except ImportError as e:
        print(f"\n❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    test_imports()
