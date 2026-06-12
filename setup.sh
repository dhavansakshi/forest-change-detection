#!/bin/bash
echo "============================================"
echo "Forest Change Detection - Auto Setup"
echo "============================================"
echo ""

echo "Step 1: Checking Python installation..."
python3 --version
if [ $? -ne 0 ]; then
    echo "ERROR: Python not found!"
    echo "Please install Python from https://www.python.org/"
    exit 1
fi
echo "✓ Python found!"
echo ""

echo "Step 2: Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created!"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

echo "Step 3: Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated!"
echo ""

echo "Step 4: Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "✓ All dependencies installed!"
echo ""

echo "Step 5: Creating upload folder..."
mkdir -p static/uploads
echo "✓ Upload folder ready!"
echo ""

echo "============================================"
echo "✓ Setup Complete!"
echo "============================================"
echo ""
echo "To start the application, run:"
echo "   python app.py"
echo ""
echo "Then open your browser to:"
echo "   http://127.0.0.1:5000"
echo ""
