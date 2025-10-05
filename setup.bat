@echo off
REM SEO Agent Project Setup Script for Windows
REM This script sets up the complete environment for the AI-powered SEO agent system

echo 🚀 Setting up SEO Agent Project...
echo ==================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 16+ first.
    pause
    exit /b 1
)

echo ✅ Python and Node.js are installed

REM Create Python virtual environment
echo 📦 Creating Python virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install Python dependencies
echo 📥 Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Install Node.js dependencies
echo 📥 Installing Node.js dependencies...
npm install

REM Create necessary directories
echo 📁 Creating project directories...
if not exist scripts mkdir scripts
if not exist logs mkdir logs
if not exist data mkdir data

REM Copy environment template
if not exist .env (
    echo 📋 Creating .env file from template...
    copy env.example .env
    echo ⚠️  Please edit .env file with your actual API keys!
) else (
    echo ✅ .env file already exists
)

REM Create credential placeholder files
if not exist gsc_credentials.json (
    echo 📋 Creating GSC credentials placeholder...
    echo {"type": "service_account", "project_id": "your-project", "private_key_id": "placeholder", "private_key": "placeholder", "client_email": "placeholder@your-project.iam.gserviceaccount.com", "client_id": "placeholder", "auth_uri": "https://accounts.google.com/o/oauth2/auth", "token_uri": "https://oauth2.googleapis.com/token"} > gsc_credentials.json
    echo ⚠️  Please replace gsc_credentials.json with your actual Google Search Console service account file!
)

if not exist ga4_credentials.json (
    echo 📋 Creating GA4 credentials placeholder...
    echo {"type": "service_account", "project_id": "your-project", "private_key_id": "placeholder", "private_key": "placeholder", "client_email": "placeholder@your-project.iam.gserviceaccount.com", "client_id": "placeholder", "auth_uri": "https://accounts.google.com/o/oauth2/auth", "token_uri": "https://oauth2.googleapis.com/token"} > ga4_credentials.json
    echo ⚠️  Please replace ga4_credentials.json with your actual Google Analytics service account file!
)

echo.
echo 🎉 Setup complete!
echo ==================
echo.
echo Next steps:
echo 1. Edit .env file with your API keys:
echo    - Get Groq API key from: https://console.groq.com/keys
echo    - Set your GA4 Property ID
echo.
echo 2. Set up Google credentials:
echo    - Replace gsc_credentials.json with your Google Search Console service account file
echo    - Replace ga4_credentials.json with your Google Analytics service account file
echo.
echo 3. Test the setup:
echo    venv\Scripts\activate.bat
echo    python groq_research.py "test query"
echo    node ga4-dwell-time-analyzer.js
echo.
echo 4. Read the playbooks:
echo    - FEATURE_CONTENT_PLAYBOOK.md for landing page optimization
echo    - BLOG_CONTENT_PLAYBOOK.md for blog content optimization
echo.
echo Happy optimizing! 🚀
pause
