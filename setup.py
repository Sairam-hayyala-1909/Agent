#!/usr/bin/env python3
"""
Setup script for RAG Application
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    
    # Choose requirements file based on system capabilities
    if check_gpu_availability():
        print("   🚀 GPU detected, installing full requirements...")
        requirements_file = "requirements.txt"
    else:
        print("   💻 CPU-only system, installing simple requirements...")
        requirements_file = "requirements_simple.txt"
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_file])
        print("   ✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"   ❌ Failed to install requirements: {e}")
        return False

def check_gpu_availability():
    """Check if GPU is available"""
    try:
        import torch
        return torch.cuda.is_available()
    except ImportError:
        return False

def create_sample_pdf():
    """Create a sample PDF for testing"""
    print("📄 Creating sample PDF...")
    
    sample_content = """
    Introduction to Artificial Intelligence

    Artificial Intelligence (AI) is a branch of computer science that aims to create intelligent machines that can perform tasks that typically require human intelligence. These tasks include learning, reasoning, problem-solving, perception, and language understanding.

    Key Areas of AI:

    1. Machine Learning: A subset of AI that focuses on algorithms that can learn from data without being explicitly programmed.

    2. Natural Language Processing: The ability of computers to understand, interpret, and generate human language.

    3. Computer Vision: The field of AI that enables machines to interpret and understand visual information from the world.

    4. Robotics: The intersection of AI and robotics, creating machines that can perform physical tasks.

    Applications of AI:

    - Healthcare: Medical diagnosis, drug discovery, personalized treatment
    - Finance: Algorithmic trading, fraud detection, credit scoring
    - Transportation: Autonomous vehicles, traffic optimization
    - Entertainment: Recommendation systems, content generation
    - Education: Personalized learning, intelligent tutoring systems

    Challenges in AI:

    - Data Quality: AI systems require large amounts of high-quality data
    - Bias and Fairness: Ensuring AI systems are fair and unbiased
    - Interpretability: Making AI decisions understandable to humans
    - Safety: Ensuring AI systems are safe and reliable
    - Privacy: Protecting sensitive data used in AI systems

    Future of AI:

    The future of AI holds great promise with advances in quantum computing, neuromorphic computing, and more sophisticated algorithms. However, it also presents challenges in terms of ethics, regulation, and the impact on society.

    Conclusion:

    Artificial Intelligence is transforming various industries and has the potential to solve complex problems. However, it requires careful consideration of ethical implications and responsible development to ensure it benefits humanity.
    """
    
    try:
        with open("sample.pdf", "w", encoding="utf-8") as f:
            f.write(sample_content)
        print("   ✅ Sample PDF created successfully!")
        return True
    except Exception as e:
        print(f"   ❌ Failed to create sample PDF: {e}")
        return False

def main():
    """Main setup function"""
    print("🔧 RAG Application Setup")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    print(f"✅ Python version: {sys.version}")
    
    # Install requirements
    if not install_requirements():
        print("❌ Setup failed during requirements installation!")
        sys.exit(1)
    
    # Create sample PDF
    if not create_sample_pdf():
        print("⚠️  Warning: Could not create sample PDF")
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Run the application:")
    print("   python app_simple.py  # For CPU-only systems")
    print("   python app.py         # For systems with GPU")
    print("\n2. Test the application:")
    print("   python run_demo.py")
    print("\n3. Use with Postman or requests:")
    print("   python test_client.py")
    
    print("\n📚 API Endpoints:")
    print("   GET  /health        - Health check")
    print("   POST /initialize    - Initialize models")
    print("   POST /upload_pdf    - Upload PDF file")
    print("   POST /query         - Query documents")
    print("   GET  /status        - System status")

if __name__ == "__main__":
    main()
