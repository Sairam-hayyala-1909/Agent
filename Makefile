# RAG Application Makefile for Windows
# Usage: make <target>

# Variables
PYTHON = python
PIP = pip
VENV_NAME = rag_env
APP_NAME = app_enhanced.py
APP_METRICS = app_with_metrics.py
SAMPLE_PDF = sample.pdf
REQUIREMENTS = requirements_simple.txt

# Colors for output (Windows compatible)
GREEN = echo.
BLUE = echo.
YELLOW = echo.
RED = echo.

.PHONY: help setup install-deps create-venv activate-venv create-pdf start-app test-app clean all

# Default target
help:
	@$(BLUE) ========================================
	@$(BLUE) RAG Application Makefile for Windows
	@$(BLUE) ========================================
	@$(GREEN) Available targets:
	@$(GREEN)   setup       - Complete setup (recommended)
	@$(GREEN)   install-deps - Install Python dependencies
	@$(GREEN)   create-venv - Create virtual environment
	@$(GREEN)   activate-venv - Activate virtual environment
	@$(GREEN)   create-pdf  - Create sample PDF
	@$(GREEN)   start-app   - Start the RAG application
	@$(GREEN)   test-app    - Test the application
	@$(GREEN)   clean       - Clean up temporary files
	@$(GREEN)   all         - Run complete setup and start app
	@$(YELLOW) Usage: make <target>
	@$(YELLOW) Example: make setup

# Complete setup
setup: create-venv install-deps create-pdf
	@$(GREEN) ========================================
	@$(GREEN) Setup completed successfully!
	@$(GREEN) ========================================
	@$(YELLOW) Next steps:
	@$(YELLOW) 1. Run: make start-app
	@$(YELLOW) 2. In another terminal: make test-app
	@$(YELLOW) 3. Or run: python output_file.py

# Create virtual environment
create-venv:
	@$(BLUE) Creating virtual environment...
	@$(PYTHON) -m venv $(VENV_NAME)
	@$(GREEN) Virtual environment created: $(VENV_NAME)

# Install dependencies
install-deps: create-venv
	@$(BLUE) Installing dependencies...
	@$(VENV_NAME)\Scripts\activate && $(PIP) install --upgrade pip
	@$(VENV_NAME)\Scripts\activate && $(PIP) install -r $(REQUIREMENTS)
	@$(GREEN) Dependencies installed successfully!

# Activate virtual environment (for manual use)
activate-venv:
	@$(YELLOW) To activate virtual environment manually, run:
	@$(YELLOW) $(VENV_NAME)\Scripts\activate

# Create sample PDF
create-pdf:
	@$(BLUE) Creating sample PDF...
	@$(PYTHON) create_sample_pdf.py
	@$(GREEN) Sample PDF created: $(SAMPLE_PDF)

# Start the application
start-app:
	@$(BLUE) Starting RAG application...
	@$(YELLOW) Make sure to run this in a separate terminal window
	@$(YELLOW) Press Ctrl+C to stop the application
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) $(APP_NAME)

# Start the application with metrics
start-metrics:
	@$(BLUE) Starting RAG application with metrics...
	@$(YELLOW) Make sure to run this in a separate terminal window
	@$(YELLOW) Press Ctrl+C to stop the application
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) $(APP_METRICS)

# Test the application
test-app:
	@$(BLUE) Testing RAG application...
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) output_file.py
	@$(GREEN) Test completed!

# Test the application with metrics
test-metrics:
	@$(BLUE) Testing RAG application with metrics...
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) output_file_with_metrics.py
	@$(GREEN) Metrics test completed!

# Test metrics specifically
test-metrics-detailed:
	@$(BLUE) Testing detailed metrics...
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) test_metrics.py
	@$(GREEN) Detailed metrics test completed!

# Test with multiple questions
test-questions:
	@$(BLUE) Testing with multiple questions...
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) test_questions.py
	@$(GREEN) Multi-question test completed!

# Run demo
demo:
	@$(BLUE) Running complete demo...
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) run_demo.py
	@$(GREEN) Demo completed!

# Clean up temporary files
clean:
	@$(BLUE) Cleaning up temporary files...
	@if exist temp_*.pdf del temp_*.pdf
	@if exist __pycache__ rmdir /s /q __pycache__
	@if exist *.pyc del *.pyc
	@$(GREEN) Cleanup completed!

# Clean everything including virtual environment
clean-all: clean
	@$(BLUE) Cleaning virtual environment...
	@if exist $(VENV_NAME) rmdir /s /q $(VENV_NAME)
	@$(GREEN) Complete cleanup done!

# Run everything (setup + start)
all: setup
	@$(BLUE) Starting application after setup...
	@$(YELLOW) Application will start in 5 seconds...
	@timeout /t 5 /nobreak >nul
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) $(APP_NAME)

# Quick test (assumes app is running)
quick-test:
	@$(BLUE) Quick test (assumes app is running)...
	@$(PYTHON) output_file.py
	@$(GREEN) Quick test completed!

# Install additional packages
install-extras:
	@$(BLUE) Installing additional packages...
	@$(VENV_NAME)\Scripts\activate && $(PIP) install reportlab
	@$(GREEN) Additional packages installed!

# Check system requirements
check-system:
	@$(BLUE) Checking system requirements...
	@$(PYTHON) --version
	@$(PIP) --version
	@$(GREEN) System check completed!

# Show status
status:
	@$(BLUE) ========================================
	@$(BLUE) RAG Application Status
	@$(BLUE) ========================================
	@$(YELLOW) Python version:
	@$(PYTHON) --version
	@$(YELLOW) Virtual environment:
	@if exist $(VENV_NAME) (echo $(VENV_NAME) exists) else (echo $(VENV_NAME) not found)
	@$(YELLOW) Sample PDF:
	@if exist $(SAMPLE_PDF) (echo $(SAMPLE_PDF) exists) else (echo $(SAMPLE_PDF) not found)
	@$(YELLOW) Application files:
	@if exist $(APP_NAME) (echo $(APP_NAME) exists) else (echo $(APP_NAME) not found)
	@if exist output_file.py (echo output_file.py exists) else (echo output_file.py not found)

# Development mode (with auto-reload)
dev:
	@$(BLUE) Starting in development mode...
	@$(YELLOW) This will start the app with auto-reload enabled
	@$(VENV_NAME)\Scripts\activate && $(PYTHON) $(APP_NAME)

# Production mode (no debug)
prod:
	@$(BLUE) Starting in production mode...
	@$(YELLOW) This will start the app without debug mode
	@$(VENV_NAME)\Scripts\activate && set FLASK_ENV=production && $(PYTHON) $(APP_NAME)

# Backup current setup
backup:
	@$(BLUE) Creating backup...
	@if not exist backup mkdir backup
	@copy *.py backup\
	@copy *.txt backup\
	@copy *.json backup\
	@$(GREEN) Backup created in backup\ folder

# Restore from backup
restore:
	@$(BLUE) Restoring from backup...
	@copy backup\*.py .
	@copy backup\*.txt .
	@copy backup\*.json .
	@$(GREEN) Restored from backup!

# Show help for specific target
help-setup:
	@$(BLUE) Setup target will:
	@$(YELLOW) 1. Create virtual environment
	@$(YELLOW) 2. Install all dependencies
	@$(YELLOW) 3. Create sample PDF
	@$(GREEN) Run: make setup

help-test:
	@$(BLUE) Test targets available:
	@$(YELLOW) test-app      - Test with default question
	@$(YELLOW) test-questions - Test with multiple questions
	@$(YELLOW) demo          - Run complete demo
	@$(YELLOW) quick-test    - Quick test (assumes app running)
	@$(GREEN) Run: make test-app

# Default target when no target specified
.DEFAULT_GOAL := help
