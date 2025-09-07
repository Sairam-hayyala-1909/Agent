@echo off
REM RAG Application Setup Script for Windows
REM Usage: setup.bat [command]

setlocal enabledelayedexpansion

REM Colors
set "GREEN=[92m"
set "BLUE=[94m"
set "YELLOW=[93m"
set "RED=[91m"
set "RESET=[0m"

REM Variables
set "PYTHON=python"
set "PIP=pip"
set "VENV_NAME=rag_env"
set "APP_NAME=app_enhanced.py"
set "SAMPLE_PDF=sample.pdf"
set "REQUIREMENTS=requirements_simple.txt"

if "%1"=="" goto :help
if "%1"=="help" goto :help
if "%1"=="setup" goto :setup
if "%1"=="install-deps" goto :install-deps
if "%1"=="create-venv" goto :create-venv
if "%1"=="create-pdf" goto :create-pdf
if "%1"=="start-app" goto :start-app
if "%1"=="test-app" goto :test-app
if "%1"=="test-questions" goto :test-questions
if "%1"=="demo" goto :demo
if "%1"=="clean" goto :clean
if "%1"=="clean-all" goto :clean-all
if "%1"=="all" goto :all
if "%1"=="quick-test" goto :quick-test
if "%1"=="status" goto :status
if "%1"=="dev" goto :dev
if "%1"=="prod" goto :prod
if "%1"=="backup" goto :backup
if "%1"=="restore" goto :restore
goto :help

:help
echo %BLUE%========================================
echo RAG Application Setup Script for Windows
echo ========================================%RESET%
echo %GREEN%Available commands:
echo   setup       - Complete setup (recommended)
echo   install-deps - Install Python dependencies
echo   create-venv - Create virtual environment
echo   create-pdf  - Create sample PDF
echo   start-app   - Start the RAG application
echo   test-app    - Test the application
echo   test-questions - Test with multiple questions
echo   demo        - Run complete demo
echo   clean       - Clean up temporary files
echo   clean-all   - Clean everything including venv
echo   all         - Run complete setup and start app
echo   quick-test  - Quick test (assumes app running)
echo   status      - Show system status
echo   dev         - Start in development mode
echo   prod        - Start in production mode
echo   backup      - Backup current setup
echo   restore     - Restore from backup%RESET%
echo.
echo %YELLOW%Usage: setup.bat [command]
echo Example: setup.bat setup%RESET%
goto :eof

:setup
echo %BLUE%Starting complete setup...%RESET%
call :create-venv
call :install-deps
call :create-pdf
echo.
echo %GREEN%========================================
echo Setup completed successfully!
echo ========================================%RESET%
echo %YELLOW%Next steps:
echo 1. Run: setup.bat start-app
echo 2. In another terminal: setup.bat test-app
echo 3. Or run: python output_file.py%RESET%
goto :eof

:create-venv
echo %BLUE%Creating virtual environment...%RESET%
%PYTHON% -m venv %VENV_NAME%
if errorlevel 1 (
    echo %RED%Error: Failed to create virtual environment%RESET%
    goto :eof
)
echo %GREEN%Virtual environment created: %VENV_NAME%%RESET%
goto :eof

:install-deps
echo %BLUE%Installing dependencies...%RESET%
call %VENV_NAME%\Scripts\activate.bat
if errorlevel 1 (
    echo %RED%Error: Failed to activate virtual environment%RESET%
    goto :eof
)
%PIP% install --upgrade pip
%PIP% install -r %REQUIREMENTS%
if errorlevel 1 (
    echo %RED%Error: Failed to install dependencies%RESET%
    goto :eof
)
echo %GREEN%Dependencies installed successfully!%RESET%
goto :eof

:create-pdf
echo %BLUE%Creating sample PDF...%RESET%
%PYTHON% create_sample_pdf.py
if errorlevel 1 (
    echo %RED%Error: Failed to create sample PDF%RESET%
    goto :eof
)
echo %GREEN%Sample PDF created: %SAMPLE_PDF%%RESET%
goto :eof

:start-app
echo %BLUE%Starting RAG application...%RESET%
echo %YELLOW%Make sure to run this in a separate terminal window
echo Press Ctrl+C to stop the application%RESET%
call %VENV_NAME%\Scripts\activate.bat
%PYTHON% %APP_NAME%
goto :eof

:test-app
echo %BLUE%Testing RAG application...%RESET%
call %VENV_NAME%\Scripts\activate.bat
%PYTHON% output_file.py
echo %GREEN%Test completed!%RESET%
goto :eof

:test-questions
echo %BLUE%Testing with multiple questions...%RESET%
call %VENV_NAME%\Scripts\activate.bat
%PYTHON% test_questions.py
echo %GREEN%Multi-question test completed!%RESET%
goto :eof

:demo
echo %BLUE%Running complete demo...%RESET%
call %VENV_NAME%\Scripts\activate.bat
%PYTHON% run_demo.py
echo %GREEN%Demo completed!%RESET%
goto :eof

:clean
echo %BLUE%Cleaning up temporary files...%RESET%
if exist temp_*.pdf del temp_*.pdf
if exist __pycache__ rmdir /s /q __pycache__
if exist *.pyc del *.pyc
echo %GREEN%Cleanup completed!%RESET%
goto :eof

:clean-all
echo %BLUE%Cleaning everything...%RESET%
call :clean
if exist %VENV_NAME% rmdir /s /q %VENV_NAME%
echo %GREEN%Complete cleanup done!%RESET%
goto :eof

:all
echo %BLUE%Running complete setup and starting app...%RESET%
call :setup
echo %YELLOW%Application will start in 5 seconds...%RESET%
timeout /t 5 /nobreak >nul
call :start-app
goto :eof

:quick-test
echo %BLUE%Quick test (assumes app is running)...%RESET%
%PYTHON% output_file.py
echo %GREEN%Quick test completed!%RESET%
goto :eof

:status
echo %BLUE%========================================
echo RAG Application Status
echo ========================================%RESET%
echo %YELLOW%Python version:%RESET%
%PYTHON% --version
echo %YELLOW%Virtual environment:%RESET%
if exist %VENV_NAME% (
    echo %GREEN%%VENV_NAME% exists%RESET%
) else (
    echo %RED%%VENV_NAME% not found%RESET%
)
echo %YELLOW%Sample PDF:%RESET%
if exist %SAMPLE_PDF% (
    echo %GREEN%%SAMPLE_PDF% exists%RESET%
) else (
    echo %RED%%SAMPLE_PDF% not found%RESET%
)
echo %YELLOW%Application files:%RESET%
if exist %APP_NAME% (
    echo %GREEN%%APP_NAME% exists%RESET%
) else (
    echo %RED%%APP_NAME% not found%RESET%
)
if exist output_file.py (
    echo %GREEN%output_file.py exists%RESET%
) else (
    echo %RED%output_file.py not found%RESET%
)
goto :eof

:dev
echo %BLUE%Starting in development mode...%RESET%
echo %YELLOW%This will start the app with auto-reload enabled%RESET%
call %VENV_NAME%\Scripts\activate.bat
%PYTHON% %APP_NAME%
goto :eof

:prod
echo %BLUE%Starting in production mode...%RESET%
echo %YELLOW%This will start the app without debug mode%RESET%
call %VENV_NAME%\Scripts\activate.bat
set FLASK_ENV=production
%PYTHON% %APP_NAME%
goto :eof

:backup
echo %BLUE%Creating backup...%RESET%
if not exist backup mkdir backup
copy *.py backup\
copy *.txt backup\
copy *.json backup\
echo %GREEN%Backup created in backup\ folder%RESET%
goto :eof

:restore
echo %BLUE%Restoring from backup...%RESET%
copy backup\*.py .
copy backup\*.txt .
copy backup\*.json .
echo %GREEN%Restored from backup!%RESET%
goto :eof
