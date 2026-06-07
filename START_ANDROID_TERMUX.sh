#!/bin/bash
# J.A.R.V.I.S. Android Launcher (Termux)

echo -e "\033[1;36m"
echo "  ====================================================="
echo "    J.A.R.V.I.S. - STARK INDUSTRIES AI (MOBILE)"
echo "  ====================================================="
echo -e "\033[0m"

# Ensure dependencies
echo -e "\033[0;34m[..] Verifying environment...\033[0m"
pkg install python -y &>/dev/null
pip install flask flask-cors anthropic psutil -q

echo -e "\033[0;32m[OK] Environment Ready\033[0m"
echo -e "\033[1;36m[..] Starting J.A.R.V.I.S. Interface...\033[0m"
echo ""
echo "  1. Open Chrome on your phone."
echo "  2. Go to: http://localhost:5000"
echo "  3. IMPORTANT: Tap Chrome Menu (...) and select"
echo "     'Add to Home Screen' to install as an APP."
echo ""
echo -e "\033[0;33m  Keep this terminal running in the background!\033[0m"
echo "  Press Ctrl+C to shutdown."
echo ""

# Run background server
python app.py
