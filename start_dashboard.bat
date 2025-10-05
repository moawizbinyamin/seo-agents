@echo off
REM SEO Agent Web Dashboard Startup Script for Windows

echo 🚀 Starting SEO Agent Web Dashboard...
echo =====================================

REM Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found. Please run setup first.
    pause
    exit /b 1
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if Flask app exists
if not exist "app.py" (
    echo ❌ Flask app not found. Please ensure app.py exists.
    pause
    exit /b 1
)

REM Start the Flask application
echo 🌐 Starting web server...
echo 📱 Dashboard will be available at: http://localhost:5000
echo 👤 Default admin credentials:
echo    Username: admin
echo    Password: admin123
echo.
echo Press Ctrl+C to stop the server
echo =====================================

python app.py
pause
