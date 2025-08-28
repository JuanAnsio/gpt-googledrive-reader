#!/bin/bash

# Google Drive GPT API Server Startup Script

echo "🚀 Starting Google Drive GPT API Server..."

# Check if service account file exists
if [ ! -f "service-account.json" ]; then
    echo "❌ Error: service-account.json not found!"
    echo "Please place your Google service account JSON file in the current directory."
    exit 1
fi

# Check if Python dependencies are installed
echo "📦 Checking dependencies..."
python3 -c "import flask, google.auth, googleapiclient" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📥 Installing dependencies..."
    pip3 install -r requirements.txt
fi

# Kill any existing server on port 8080
echo "🔄 Checking for existing server..."
lsof -ti:8080 | xargs kill -9 2>/dev/null

# Start the server
echo "🌟 Starting server on http://localhost:8080"
echo "📋 Health check: http://localhost:8080/health"
echo ""
echo "💡 To make this accessible to ChatGPT:"
echo "   1. Install ngrok: https://ngrok.com/download"
echo "   2. In another terminal, run: ngrok http 8080"
echo "   3. Use the HTTPS URL in your GPT configuration"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 gpt_api_server.py
