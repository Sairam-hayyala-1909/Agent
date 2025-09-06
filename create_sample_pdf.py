#!/usr/bin/env python3
"""
Create a proper sample PDF for testing
"""

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

def create_sample_pdf():
    """Create a sample PDF with AI content"""
    
    # Create a new PDF
    c = canvas.Canvas("sample.pdf", pagesize=letter)
    width, height = letter
    
    # Set font
    c.setFont("Helvetica", 12)
    
    # Title
    c.drawString(100, height - 100, "Introduction to Artificial Intelligence")
    c.setFont("Helvetica", 10)
    
    # Content
    content = [
        "Artificial Intelligence (AI) is a branch of computer science that aims to create",
        "intelligent machines that can perform tasks that typically require human intelligence.",
        "These tasks include learning, reasoning, problem-solving, perception, and language",
        "understanding.",
        "",
        "Key Areas of AI:",
        "",
        "1. Machine Learning: A subset of AI that focuses on algorithms that can learn",
        "   from data without being explicitly programmed.",
        "",
        "2. Natural Language Processing: The ability of computers to understand,",
        "   interpret, and generate human language.",
        "",
        "3. Computer Vision: The field of AI that enables machines to interpret and",
        "   understand visual information from the world.",
        "",
        "4. Robotics: The intersection of AI and robotics, creating machines that can",
        "   perform physical tasks.",
        "",
        "Applications of AI:",
        "",
        "- Healthcare: Medical diagnosis, drug discovery, personalized treatment",
        "- Finance: Algorithmic trading, fraud detection, credit scoring",
        "- Transportation: Autonomous vehicles, traffic optimization",
        "- Entertainment: Recommendation systems, content generation",
        "- Education: Personalized learning, intelligent tutoring systems",
        "",
        "Challenges in AI:",
        "",
        "- Data Quality: AI systems require large amounts of high-quality data",
        "- Bias and Fairness: Ensuring AI systems are fair and unbiased",
        "- Interpretability: Making AI decisions understandable to humans",
        "- Safety: Ensuring AI systems are safe and reliable",
        "- Privacy: Protecting sensitive data used in AI systems",
        "",
        "Future of AI:",
        "",
        "The future of AI holds great promise with advances in quantum computing,",
        "neuromorphic computing, and more sophisticated algorithms. However, it also",
        "presents challenges in terms of ethics, regulation, and the impact on society.",
        "",
        "Conclusion:",
        "",
        "Artificial Intelligence is transforming various industries and has the potential",
        "to solve complex problems. However, it requires careful consideration of ethical",
        "implications and responsible development to ensure it benefits humanity."
    ]
    
    # Draw content
    y_position = height - 150
    for line in content:
        if y_position < 100:  # Start new page if needed
            c.showPage()
            y_position = height - 100
            c.setFont("Helvetica", 10)
        
        c.drawString(100, y_position, line)
        y_position -= 15
    
    # Save the PDF
    c.save()
    print("✅ Sample PDF created successfully!")

if __name__ == "__main__":
    create_sample_pdf()
