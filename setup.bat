@echo off
echo ============================================
echo Forest Change Detection - Auto Setup
echo ============================================
echo.

echo Step 1: Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python from https://www.python.org/
    echo Make sure to check "Add Python to PATH"
    pause
    exit /b 1
)
echo ✓ Python found!
echo.

echo Step 2: Creating virtual environment...
if not exist venv (
    python -m venv venv
    echo ✓ Virtual environment created!
) else (
    echo ✓ Virtual environment already exists
)
echo.

echo Step 3: Activating virtual environment...
call venv\Scripts\activate.bat
echo ✓ Virtual environment activated!
echo.

echo Step 4: Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ All dependencies installed!
echo.

echo Step 5: Creating upload folder...
if not exist static\uploads mkdir static\uploads
echo ✓ Upload folder ready!
echo.

echo ============================================
echo ✓ Setup Complete!
echo ============================================
echo.
echo To start the application, run:
echo   python app.py
echo.
echo Then open your browser to:
echo   http://127.0.0.1:5000
echo.
pause
