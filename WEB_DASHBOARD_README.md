# 🚀 SEO Agent Web Dashboard

An advanced web interface for the SEO Agent project featuring interactive charts, data visualization, export capabilities, and user management.

## ✨ Features

### 🎯 **Advanced Dashboard**
- **Real-time Analytics**: Live stats and performance metrics
- **Interactive Charts**: Activity trends and analysis type distribution
- **Recent Activity**: Quick access to latest analyses
- **Responsive Design**: Works on desktop, tablet, and mobile

### 🤖 **AI Research Tool**
- **Groq Integration**: Powered by advanced AI models
- **Real-time Results**: Stream responses with detailed insights
- **Export Capabilities**: Download research results as text files
- **History Tracking**: Save and revisit previous research

### 🔍 **Google Search Console Analysis**
- **Keyword Analysis**: Cannibalization detection and performance metrics
- **Page Analysis**: Individual page performance tracking
- **Structured Data**: Tables, charts, and visual representations
- **CSV Export**: Download analysis results for further processing

### 📊 **Google Analytics 4 Analysis**
- **Dwell Time Analysis**: Comprehensive engagement metrics
- **Page Performance**: Individual page or site-wide analysis
- **Visual Reports**: Charts and graphs for better insights
- **Data Export**: Export analytics data for reporting

### 👥 **User Management**
- **Multi-user Support**: Individual accounts and analysis history
- **Admin Panel**: User management and system overview
- **Secure Authentication**: Password-protected access
- **Session Management**: Persistent login sessions

### 📈 **Data Visualization**
- **Interactive Charts**: Chart.js powered visualizations
- **Real-time Updates**: Live data refresh capabilities
- **Export Options**: Multiple format support (CSV, TXT)
- **Responsive Graphs**: Mobile-friendly chart displays

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ installed
- Node.js 16+ installed
- Google Search Console access
- Google Analytics 4 property
- Groq API account

### Installation

1. **Clone and Setup** (if not already done):
   ```bash
   # Run the automated setup script
   ./setup.sh
   
   # Or manually:
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   npm install
   ```

2. **Start the Web Dashboard**:
   ```bash
   # On Linux/Mac:
   ./start_dashboard.sh
   
   # On Windows:
   start_dashboard.bat
   
   # Or manually:
   source venv/Scripts/activate
   python app.py
   ```

3. **Access the Dashboard**:
   - Open your browser to: `http://localhost:5000`
   - Login with default credentials:
     - **Username**: `admin`
     - **Password**: `admin123`

## 🎯 How to Use

### 1. **Dashboard Overview**
- View total analyses, recent activity, and performance charts
- Monitor system usage and analysis trends
- Quick access to all tools and features

### 2. **AI Research**
- Enter research questions in natural language
- Get comprehensive, AI-powered insights
- Export results for further analysis
- View research history

### 3. **GSC Analysis**
- **Keyword Analysis**: Check for content cannibalization
- **Page Analysis**: Analyze specific page performance
- View structured data with charts and tables
- Export results as CSV files

### 4. **GA4 Analysis**
- Analyze dwell time and engagement metrics
- Specify pages or analyze entire site
- View performance visualizations
- Export analytics data

### 5. **History & Export**
- View all previous analyses
- Export results in multiple formats
- Track analysis performance over time
- Manage analysis history

## 🔧 Configuration

### Environment Variables (.env)
```bash
GROQ_API_KEY=your_groq_api_key_here
GA4_PROPERTY_ID=your_property_id_here
```

### Credential Files
- `gsc_credentials.json`: Google Search Console service account
- `ga4_credentials.json`: Google Analytics service account

### Database
- SQLite database (`seo_agent.db`) created automatically
- Stores user accounts and analysis history
- Admin user created on first run

## 📊 Dashboard Features

### **Stats Cards**
- Total Analyses: Complete analysis count
- AI Research: Groq-powered research count
- GSC Analysis: Search Console analysis count
- GA4 Analysis: Analytics analysis count

### **Interactive Charts**
- **Activity Chart**: Analysis trends over time
- **Type Distribution**: Analysis type breakdown
- **Performance Metrics**: System usage statistics

### **Recent Activity**
- Latest analyses with quick access
- Analysis type indicators
- Date and time stamps
- Direct result viewing

## 🔐 User Management

### **Default Admin Account**
- Username: `admin`
- Password: `admin123`
- Full system access and user management

### **User Registration**
- Self-registration available
- Individual analysis history
- Secure password storage
- Session management

### **Admin Panel**
- User management
- System overview
- Analysis monitoring
- Access control

## 📈 Export Capabilities

### **Supported Formats**
- **CSV**: Structured data (GSC analysis)
- **TXT**: Text results (AI research, GA4)
- **JSON**: Raw data export

### **Export Features**
- Individual analysis export
- Bulk export capabilities
- Custom filename generation
- Direct download functionality

## 🎨 Interface Features

### **Modern Design**
- Bootstrap 5 responsive framework
- Font Awesome icons
- Custom CSS styling
- Mobile-friendly interface

### **Interactive Elements**
- Real-time loading indicators
- Smooth animations and transitions
- Dynamic content updates
- Responsive navigation

### **User Experience**
- Intuitive navigation
- Quick access buttons
- Contextual help
- Error handling and feedback

## 🔧 Technical Details

### **Backend**
- Flask 3.0 web framework
- SQLAlchemy database ORM
- Flask-Login authentication
- RESTful API endpoints

### **Frontend**
- HTML5/CSS3/JavaScript
- Bootstrap 5 UI framework
- Chart.js data visualization
- AJAX API communication

### **Database**
- SQLite for development
- User accounts and sessions
- Analysis history storage
- Configurable for production

## 🚀 Production Deployment

### **Environment Setup**
```bash
# Set production environment
export FLASK_ENV=production
export SECRET_KEY=your-secret-key-here

# Use production database
export DATABASE_URL=postgresql://user:pass@host/db
```

### **Security Considerations**
- Change default admin password
- Use strong secret keys
- Enable HTTPS in production
- Configure proper database permissions

## 📝 API Endpoints

### **Authentication**
- `POST /login` - User login
- `POST /register` - User registration
- `GET /logout` - User logout

### **Analysis APIs**
- `POST /api/groq-research` - AI research
- `POST /api/gsc-analysis` - GSC analysis
- `POST /api/ga4-analysis` - GA4 analysis

### **Data APIs**
- `GET /api/history` - Analysis history
- `GET /api/stats` - Dashboard statistics
- `GET /api/export/<id>` - Export analysis

## 🎉 Success Metrics

Your SEO Agent Web Dashboard provides:
- **Professional Interface**: Modern, intuitive web interface
- **Real-time Analysis**: Live data processing and visualization
- **Team Collaboration**: Multi-user support and sharing
- **Data Export**: Multiple format support for reporting
- **Scalable Architecture**: Ready for production deployment

## 📞 Support

For issues or questions:
1. Check the command-line tools first
2. Verify API credentials and configuration
3. Review the Flask application logs
4. Test individual components

---

**🎯 Ready to scale your SEO operations with a professional web interface!**

Your SEO Agent now has both powerful command-line tools AND a beautiful web dashboard for maximum productivity and team collaboration.
