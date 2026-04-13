#!/bin/bash

# Adult Income Analytics Dashboard - Quick Start Script
# This script sets up and runs the Streamlit dashboard

echo "🚀 Starting Adult Income Analytics Dashboard..."
echo ""
echo "📦 Ensuring all dependencies are installed..."

# Install requirements
pip install -r requirements.txt

echo ""
echo "✅ Dependencies installed successfully!"
echo ""
echo "🎯 Starting Streamlit dashboard..."
echo "📍 The dashboard will open at: http://localhost:8501"
echo ""
echo "💡 Tip: To stop the dashboard, press Ctrl+C"
echo ""

# Run the Streamlit app
streamlit run app.py
