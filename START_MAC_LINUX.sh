#!/bin/bash

echo ""
echo "====================================================="
echo "  J.A.R.V.I.S. - STARK INDUSTRIES AI ASSISTANT"
echo "====================================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 not found. Install it first:"
    echo "  Mac: brew install python3"
    echo "  Linux: sudo apt install python3 python3-pip"
    exit 1
fi

echo "[OK] Python found: $(python3 --version)"
echo "[..] Installing dependencies..."
pip3 install -r requirements.txt -q

echo "[OK] Dependencies ready"
echo "[..] Starting J.A.R.V.I.S...."
echo ""
echo "  Open browser: http://localhost:5000"
echo "  Stop server:  Ctrl+C"
echo ""

python3 app.py
