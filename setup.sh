#!/bin/bash
# SEO Agent Project Setup Script
# This script sets up the complete environment for the AI-powered SEO agent system

set -e  # Exit on any error

echo "🚀 Setting up SEO Agent Project..."
echo "=================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 16+ first."
    exit 1
fi

echo "✅ Python and Node.js are installed"

# Create Python virtual environment
echo "📦 Creating Python virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install Python dependencies
echo "📥 Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Install Node.js dependencies
echo "📥 Installing Node.js dependencies..."
npm install

# Create necessary directories
echo "📁 Creating project directories..."
mkdir -p scripts
mkdir -p logs
mkdir -p data

# Copy environment template
if [ ! -f .env ]; then
    echo "📋 Creating .env file from template..."
    cp env.example .env
    echo "⚠️  Please edit .env file with your actual API keys!"
else
    echo "✅ .env file already exists"
fi

# Create credential placeholder files
if [ ! -f gsc_credentials.json ]; then
    echo "📋 Creating GSC credentials placeholder..."
    echo '{"type": "service_account", "project_id": "your-project", "private_key_id": "placeholder", "private_key": "placeholder", "client_email": "placeholder@your-project.iam.gserviceaccount.com", "client_id": "placeholder", "auth_uri": "https://accounts.google.com/o/oauth2/auth", "token_uri": "https://oauth2.googleapis.com/token"}' > gsc_credentials.json
    echo "⚠️  Please replace gsc_credentials.json with your actual Google Search Console service account file!"
fi

if [ ! -f ga4_credentials.json ]; then
    echo "📋 Creating GA4 credentials placeholder..."
    echo '{"type": "service_account", "project_id": "your-project", "private_key_id": "placeholder", "private_key": "placeholder", "client_email": "placeholder@your-project.iam.gserviceaccount.com", "client_id": "placeholder", "auth_uri": "https://accounts.google.com/o/oauth2/auth", "token_uri": "https://oauth2.googleapis.com/token"}' > ga4_credentials.json
    echo "⚠️  Please replace ga4_credentials.json with your actual Google Analytics service account file!"
fi

echo ""
echo "🎉 Setup complete!"
echo "=================="
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API keys:"
echo "   - Get Groq API key from: https://console.groq.com/keys"
echo "   - Set your GA4 Property ID"
echo ""
echo "2. Set up Google credentials:"
echo "   - Replace gsc_credentials.json with your Google Search Console service account file"
echo "   - Replace ga4_credentials.json with your Google Analytics service account file"
echo ""
echo "3. Test the setup:"
echo "   source venv/bin/activate"
echo "   python groq_research.py 'test query'"
echo "   node ga4-dwell-time-analyzer.js"
echo ""
echo "4. Read the playbooks:"
echo "   - FEATURE_CONTENT_PLAYBOOK.md for landing page optimization"
echo "   - BLOG_CONTENT_PLAYBOOK.md for blog content optimization"
echo ""
echo "Happy optimizing! 🚀"
