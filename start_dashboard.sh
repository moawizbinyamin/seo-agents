#!/bin/bash
# SEO Agent Web Dashboard Startup Script

echo "🚀 Starting SEO Agent Web Dashboard..."
echo "====================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first."
    exit 1
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/Scripts/activate

# Check if Flask app exists
if [ ! -f "app.py" ]; then
    echo "❌ Flask app not found. Please ensure app.py exists."
    exit 1
fi

# Start the Flask application
echo "🌐 Starting web server..."
echo "📱 Dashboard will be available at: http://localhost:5000"
echo "👤 Default admin credentials:"
echo "   Username: admin"
echo "   Password: admin123"
echo ""
echo "Press Ctrl+C to stop the server"
echo "====================================="

python app.py
