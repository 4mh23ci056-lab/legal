#!/bin/bash
# AI Legal Auditor - Linux/Mac Startup Script

echo "========================================"
echo "  AI LEGAL AUDITOR - STARTUP"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ from python.org"
    exit 1
fi

echo "[OK] Python is installed: $(python3 --version)"
echo ""

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "[Warning] .env file not found"
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "[OK] Created .env file from .env.example"
        echo "Please edit .env and add your OPENAI_API_KEY"
        exit 1
    else
        echo "Error: .env.example not found"
        exit 1
    fi
fi

echo "[OK] .env file found"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
    echo "[OK] Virtual environment created"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "[OK] Virtual environment activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "[Error] Failed to install dependencies"
    echo "Running pip install with output..."
    pip install -r requirements.txt
    exit 1
fi

echo "[OK] Dependencies installed"
echo ""

# Create required directories
mkdir -p uploads
mkdir -p outputs

echo "[OK] Directories created"
echo ""

# Run startup check
echo "Running startup checks..."
python3 startup_check.py
echo ""

# Ask if user wants to start the server
read -p "Start the Flask server now? (y/n): " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]
then
    echo ""
    echo "Starting Flask server..."
    echo ""
    echo "Open your browser to: http://localhost:5000"
    echo "Press Ctrl+C to stop the server"
    echo ""
    cd backend
    python3 app.py
else
    echo ""
    echo "To start the server manually:"
    echo "  source venv/bin/activate  # On Mac/Linux"
    echo "  cd backend"
    echo "  python3 app.py"
    echo ""
    echo "Then open: http://localhost:5000 in your browser"
fi
