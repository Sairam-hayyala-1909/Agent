# RAG Application Setup Script for Windows PowerShell
# Usage: .\setup.ps1 [command]

param(
    [string]$Command = "help"
)

# Variables
$Python = "python"
$Pip = "pip"
$VenvName = "rag_env"
$AppName = "app_enhanced.py"
$SamplePdf = "sample.pdf"
$Requirements = "requirements_simple.txt"

# Colors
$Green = "Green"
$Blue = "Cyan"
$Yellow = "Yellow"
$Red = "Red"

function Write-ColorOutput {
    param([string]$Message, [string]$Color = "White")
    Write-Host $Message -ForegroundColor $Color
}

function Show-Help {
    Write-ColorOutput "========================================" $Blue
    Write-ColorOutput "RAG Application Setup Script for Windows"
    Write-ColorOutput "========================================" $Blue
    Write-ColorOutput "Available commands:" $Green
    Write-ColorOutput "  setup         - Complete setup (recommended)" $Green
    Write-ColorOutput "  install-deps  - Install Python dependencies" $Green
    Write-ColorOutput "  create-venv   - Create virtual environment" $Green
    Write-ColorOutput "  create-pdf    - Create sample PDF" $Green
    Write-ColorOutput "  start-app     - Start the RAG application" $Green
    Write-ColorOutput "  test-app      - Test the application" $Green
    Write-ColorOutput "  test-questions - Test with multiple questions" $Green
    Write-ColorOutput "  demo          - Run complete demo" $Green
    Write-ColorOutput "  clean         - Clean up temporary files" $Green
    Write-ColorOutput "  clean-all     - Clean everything including venv" $Green
    Write-ColorOutput "  all           - Run complete setup and start app" $Green
    Write-ColorOutput "  quick-test    - Quick test (assumes app running)" $Green
    Write-ColorOutput "  status        - Show system status" $Green
    Write-ColorOutput "  dev           - Start in development mode" $Green
    Write-ColorOutput "  prod          - Start in production mode" $Green
    Write-ColorOutput "  backup        - Backup current setup" $Green
    Write-ColorOutput "  restore       - Restore from backup" $Green
    Write-ColorOutput ""
    Write-ColorOutput "Usage: .\setup.ps1 [command]" $Yellow
    Write-ColorOutput "Example: .\setup.ps1 setup" $Yellow
}

function Invoke-Setup {
    Write-ColorOutput "Starting complete setup..." $Blue
    Invoke-CreateVenv
    Invoke-InstallDeps
    Invoke-CreatePdf
    Write-ColorOutput ""
    Write-ColorOutput "========================================" $Green
    Write-ColorOutput "Setup completed successfully!" $Green
    Write-ColorOutput "========================================" $Green
    Write-ColorOutput "Next steps:" $Yellow
    Write-ColorOutput "1. Run: .\setup.ps1 start-app" $Yellow
    Write-ColorOutput "2. In another terminal: .\setup.ps1 test-app" $Yellow
    Write-ColorOutput "3. Or run: python output_file.py" $Yellow
}

function Invoke-CreateVenv {
    Write-ColorOutput "Creating virtual environment..." $Blue
    & $Python -m venv $VenvName
    if ($LASTEXITCODE -ne 0) {
        Write-ColorOutput "Error: Failed to create virtual environment" $Red
        return
    }
    Write-ColorOutput "Virtual environment created: $VenvName" $Green
}

function Invoke-InstallDeps {
    Write-ColorOutput "Installing dependencies..." $Blue
    & "$VenvName\Scripts\Activate.ps1"
    if ($LASTEXITCODE -ne 0) {
        Write-ColorOutput "Error: Failed to activate virtual environment" $Red
        return
    }
    & $Pip install --upgrade pip
    & $Pip install -r $Requirements
    if ($LASTEXITCODE -ne 0) {
        Write-ColorOutput "Error: Failed to install dependencies" $Red
        return
    }
    Write-ColorOutput "Dependencies installed successfully!" $Green
}

function Invoke-CreatePdf {
    Write-ColorOutput "Creating sample PDF..." $Blue
    & $Python create_sample_pdf.py
    if ($LASTEXITCODE -ne 0) {
        Write-ColorOutput "Error: Failed to create sample PDF" $Red
        return
    }
    Write-ColorOutput "Sample PDF created: $SamplePdf" $Green
}

function Invoke-StartApp {
    Write-ColorOutput "Starting RAG application..." $Blue
    Write-ColorOutput "Make sure to run this in a separate terminal window" $Yellow
    Write-ColorOutput "Press Ctrl+C to stop the application" $Yellow
    & "$VenvName\Scripts\Activate.ps1"
    & $Python $AppName
}

function Invoke-TestApp {
    Write-ColorOutput "Testing RAG application..." $Blue
    & "$VenvName\Scripts\Activate.ps1"
    & $Python output_file.py
    Write-ColorOutput "Test completed!" $Green
}

function Invoke-TestQuestions {
    Write-ColorOutput "Testing with multiple questions..." $Blue
    & "$VenvName\Scripts\Activate.ps1"
    & $Python test_questions.py
    Write-ColorOutput "Multi-question test completed!" $Green
}

function Invoke-Demo {
    Write-ColorOutput "Running complete demo..." $Blue
    & "$VenvName\Scripts\Activate.ps1"
    & $Python run_demo.py
    Write-ColorOutput "Demo completed!" $Green
}

function Invoke-Clean {
    Write-ColorOutput "Cleaning up temporary files..." $Blue
    Get-ChildItem -Path "temp_*.pdf" -ErrorAction SilentlyContinue | Remove-Item
    if (Test-Path "__pycache__") {
        Remove-Item -Recurse -Force "__pycache__"
    }
    Get-ChildItem -Path "*.pyc" -ErrorAction SilentlyContinue | Remove-Item
    Write-ColorOutput "Cleanup completed!" $Green
}

function Invoke-CleanAll {
    Write-ColorOutput "Cleaning everything..." $Blue
    Invoke-Clean
    if (Test-Path $VenvName) {
        Remove-Item -Recurse -Force $VenvName
    }
    Write-ColorOutput "Complete cleanup done!" $Green
}

function Invoke-All {
    Write-ColorOutput "Running complete setup and starting app..." $Blue
    Invoke-Setup
    Write-ColorOutput "Application will start in 5 seconds..." $Yellow
    Start-Sleep -Seconds 5
    Invoke-StartApp
}

function Invoke-QuickTest {
    Write-ColorOutput "Quick test (assumes app is running)..." $Blue
    & $Python output_file.py
    Write-ColorOutput "Quick test completed!" $Green
}

function Invoke-Status {
    Write-ColorOutput "========================================" $Blue
    Write-ColorOutput "RAG Application Status" $Blue
    Write-ColorOutput "========================================" $Blue
    Write-ColorOutput "Python version:" $Yellow
    & $Python --version
    Write-ColorOutput "Virtual environment:" $Yellow
    if (Test-Path $VenvName) {
        Write-ColorOutput "$VenvName exists" $Green
    } else {
        Write-ColorOutput "$VenvName not found" $Red
    }
    Write-ColorOutput "Sample PDF:" $Yellow
    if (Test-Path $SamplePdf) {
        Write-ColorOutput "$SamplePdf exists" $Green
    } else {
        Write-ColorOutput "$SamplePdf not found" $Red
    }
    Write-ColorOutput "Application files:" $Yellow
    if (Test-Path $AppName) {
        Write-ColorOutput "$AppName exists" $Green
    } else {
        Write-ColorOutput "$AppName not found" $Red
    }
    if (Test-Path "output_file.py") {
        Write-ColorOutput "output_file.py exists" $Green
    } else {
        Write-ColorOutput "output_file.py not found" $Red
    }
}

function Invoke-Dev {
    Write-ColorOutput "Starting in development mode..." $Blue
    Write-ColorOutput "This will start the app with auto-reload enabled" $Yellow
    & "$VenvName\Scripts\Activate.ps1"
    & $Python $AppName
}

function Invoke-Prod {
    Write-ColorOutput "Starting in production mode..." $Blue
    Write-ColorOutput "This will start the app without debug mode" $Yellow
    & "$VenvName\Scripts\Activate.ps1"
    $env:FLASK_ENV = "production"
    & $Python $AppName
}

function Invoke-Backup {
    Write-ColorOutput "Creating backup..." $Blue
    if (!(Test-Path "backup")) {
        New-Item -ItemType Directory -Name "backup"
    }
    Copy-Item "*.py" "backup\"
    Copy-Item "*.txt" "backup\"
    Copy-Item "*.json" "backup\"
    Write-ColorOutput "Backup created in backup\ folder" $Green
}

function Invoke-Restore {
    Write-ColorOutput "Restoring from backup..." $Blue
    Copy-Item "backup\*.py" "."
    Copy-Item "backup\*.txt" "."
    Copy-Item "backup\*.json" "."
    Write-ColorOutput "Restored from backup!" $Green
}

# Main execution
switch ($Command.ToLower()) {
    "help" { Show-Help }
    "setup" { Invoke-Setup }
    "install-deps" { Invoke-InstallDeps }
    "create-venv" { Invoke-CreateVenv }
    "create-pdf" { Invoke-CreatePdf }
    "start-app" { Invoke-StartApp }
    "test-app" { Invoke-TestApp }
    "test-questions" { Invoke-TestQuestions }
    "demo" { Invoke-Demo }
    "clean" { Invoke-Clean }
    "clean-all" { Invoke-CleanAll }
    "all" { Invoke-All }
    "quick-test" { Invoke-QuickTest }
    "status" { Invoke-Status }
    "dev" { Invoke-Dev }
    "prod" { Invoke-Prod }
    "backup" { Invoke-Backup }
    "restore" { Invoke-Restore }
    default { 
        Write-ColorOutput "Unknown command: $Command" $Red
        Show-Help
    }
}
