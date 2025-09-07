# 🚀 RAG Application Setup Guide

This guide provides multiple ways to set up and run the RAG application on Windows.

## 📋 **Available Setup Methods**

### **1. Makefile (Recommended if Make is available)**
```bash
# Complete setup
make setup

# Start application
make start-app

# Test application
make test-app

# Show all available commands
make help
```

### **2. Batch File (Windows CMD)**
```cmd
# Complete setup
setup.bat setup

# Start application
setup.bat start-app

# Test application
setup.bat test-app

# Show all available commands
setup.bat help
```

### **3. PowerShell Script (Windows PowerShell)**
```powershell
# Complete setup
.\setup.ps1 setup

# Start application
.\setup.ps1 start-app

# Test application
.\setup.ps1 test-app

# Show all available commands
.\setup.ps1 help
```

## 🎯 **Quick Start (One Command Setup)**

### **Using Makefile:**
```bash
make all
```

### **Using Batch File:**
```cmd
setup.bat all
```

### **Using PowerShell:**
```powershell
.\setup.ps1 all
```

## 📚 **Available Commands**

| Command | Description |
|---------|-------------|
| `setup` | Complete setup (create venv, install deps, create PDF) |
| `install-deps` | Install Python dependencies |
| `create-venv` | Create virtual environment |
| `create-pdf` | Create sample PDF |
| `start-app` | Start the RAG application |
| `test-app` | Test the application |
| `test-questions` | Test with multiple questions |
| `demo` | Run complete demo |
| `clean` | Clean up temporary files |
| `clean-all` | Clean everything including venv |
| `all` | Run complete setup and start app |
| `quick-test` | Quick test (assumes app running) |
| `status` | Show system status |
| `dev` | Start in development mode |
| `prod` | Start in production mode |
| `backup` | Backup current setup |
| `restore` | Restore from backup |

## 🔧 **Step-by-Step Manual Setup**

If you prefer to run commands manually:

### **1. Create Virtual Environment**
```bash
python -m venv rag_env
```

### **2. Activate Virtual Environment**
```bash
# Windows CMD
rag_env\Scripts\activate

# Windows PowerShell
rag_env\Scripts\Activate.ps1
```

### **3. Install Dependencies**
```bash
pip install --upgrade pip
pip install -r requirements_simple.txt
```

### **4. Create Sample PDF**
```bash
python create_sample_pdf.py
```

### **5. Start Application**
```bash
python app_enhanced.py
```

### **6. Test Application (in another terminal)**
```bash
python output_file.py
```

## 🎮 **Usage Examples**

### **Test with Custom Question:**
```bash
python output_file.py http://localhost:5000 "What is machine learning?"
```

### **Test Multiple Questions:**
```bash
python test_questions.py
```

### **Run Complete Demo:**
```bash
python run_demo.py
```

## 🐛 **Troubleshooting**

### **PowerShell Execution Policy Error:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### **Make Not Found:**
- Use `setup.bat` or `setup.ps1` instead
- Or install Make for Windows

### **Python Not Found:**
- Install Python 3.8+ from python.org
- Make sure Python is in PATH

### **Virtual Environment Issues:**
```bash
# Delete and recreate
rmdir /s /q rag_env
python -m venv rag_env
```

## 📁 **File Structure After Setup**

```
RAG_POC/
├── rag_env/                 # Virtual environment
├── app_enhanced.py         # Main application
├── output_file.py          # Test script
├── sample.pdf              # Sample document
├── requirements_simple.txt # Dependencies
├── Makefile               # Make commands
├── setup.bat              # Batch setup
├── setup.ps1              # PowerShell setup
└── ...                    # Other files
```

## 🚀 **Production Deployment**

### **Using Production Mode:**
```bash
# Makefile
make prod

# Batch
setup.bat prod

# PowerShell
.\setup.ps1 prod
```

### **Using Gunicorn (for production):**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app_enhanced:app
```

## 📞 **Support**

If you encounter any issues:

1. Check the `status` command: `make status` or `setup.bat status`
2. Check Python version: `python --version`
3. Check virtual environment: `make status`
4. Clean and retry: `make clean-all` then `make setup`

## 🎉 **Success Indicators**

You'll know the setup is successful when:

- ✅ Virtual environment created
- ✅ Dependencies installed
- ✅ Sample PDF created
- ✅ Application starts without errors
- ✅ Test script returns answers
- ✅ API responds to health checks

Happy coding! 🚀
