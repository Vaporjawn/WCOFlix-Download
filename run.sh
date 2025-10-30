#!/bin/bash
# Convenience script to run WCOFlix downloader with virtual environment

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run ./setup.sh first"
    exit 1
fi

# Activate virtual environment and run the script
source venv/bin/activate
python main.py
deactivate
