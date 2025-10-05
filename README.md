# SEO Agent Project 🚀

An AI-powered SEO agent system that automates content optimization using Google Search Console, Google Analytics, and AI research. This project reproduces the LinkedIn post's AI agent workflow for scaling content to nearly a million clicks per month.

## 🎯 What This Project Does

This system includes three core components:

1. **Landing Page Optimizer** - AI-powered feature page optimization
2. **Blog Optimizer** - Automated blog content creation and optimization  
3. **Analytics Tools** - Google Search Console and GA4 analysis

## 🏗️ Project Structure

```
seo-agent/
├── FEATURE_CONTENT_PLAYBOOK.md    # Landing page optimization guide
├── BLOG_CONTENT_PLAYBOOK.md       # Blog content optimization guide
├── advanced_gsc_analyzer.py       # Google Search Console analyzer
├── ga4-dwell-time-analyzer.js     # Google Analytics 4 analyzer
├── groq_research.py              # AI research tool using Groq
├── requirements.txt               # Python dependencies
├── package.json                   # Node.js dependencies
├── setup.sh                      # Automated setup script
└── env.example                   # Environment variables template
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** installed
- **Node.js 16+** installed
- **Google Search Console** access
- **Google Analytics 4** property
- **Groq API** account (free tier available)

### 1. Clone and Setup

```bash
# Run the automated setup script
./setup.sh

# Or manually:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
npm install
```

### 2. Configure API Keys

Edit the `.env` file with your credentials:

```bash
# Get from https://console.groq.com/keys
GROQ_API_KEY=your_groq_api_key_here

# Your GA4 Property ID (found in GA4 settings)
GA4_PROPERTY_ID=your_property_id_here
```

### 3. Set Up Google Credentials

1. **Google Search Console Service Account:**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a service account with Search Console API access
   - Download JSON key file as `gsc_credentials.json`

2. **Google Analytics Service Account:**
   - Same Google Cloud project
   - Enable Analytics Reporting API
   - Download JSON key file as `ga4_credentials.json`

### 4. Test the Setup

```bash
# Activate virtual environment
source venv/bin/activate

# Test AI research
python groq_research.py "What are the latest SEO trends in 2025?"

# Test GA4 analyzer
node ga4-dwell-time-analyzer.js

# Test GSC analyzer
python advanced_gsc_analyzer.py --query "best seo tools"
```

## 📖 How to Use

### Landing Page Optimization

Follow the **FEATURE_CONTENT_PLAYBOOK.md** for comprehensive feature page optimization:

```bash
# 1. Analyze current page performance
python advanced_gsc_analyzer.py --page "/features/your-feature"

# 2. Research with AI
python groq_research.py "What are the latest developments in [your feature category]?"

# 3. Analyze user engagement
node ga4-dwell-time-analyzer.js "/features/your-feature"
```

### Blog Content Optimization

Follow the **BLOG_CONTENT_PLAYBOOK.md** for blog content strategy:

```bash
# 1. Check for content cannibalization
python advanced_gsc_analyzer.py --query "your target keyword"

# 2. Research topic comprehensively
python groq_research.py "What are users saying about [topic] on Reddit?"

# 3. Analyze blog performance
node ga4-dwell-time-analyzer.js "/blog/your-post"
```

## 🛠️ Core Tools

### 1. Advanced GSC Analyzer (`advanced_gsc_analyzer.py`)

**Features:**
- Page performance analysis
- Keyword cannibalization detection
- Rising stars and fading giants identification
- SERP feature detection
- People Also Ask questions extraction

**Usage:**
```bash
# Analyze specific page
python advanced_gsc_analyzer.py --page "/features/ai-summarizer"

# Check keyword cannibalization
python advanced_gsc_analyzer.py --query "best ai tools"

# Custom date ranges
python advanced_gsc_analyzer.py --page "/blog/post" --long-days 30 --short-days 3
```

### 2. GA4 Dwell Time Analyzer (`ga4-dwell-time-analyzer.js`)

**Features:**
- Comprehensive dwell time analysis
- Scroll depth tracking
- Engagement metrics
- Performance benchmarking
- Specific page analysis

**Usage:**
```bash
# Analyze all pages
node ga4-dwell-time-analyzer.js

# Analyze specific page
node ga4-dwell-time-analyzer.js "/features/your-feature"

# Custom date range (modify script)
node ga4-dwell-time-analyzer.js "/blog/post"
```

### 3. Groq Research Tool (`groq_research.py`)

**Features:**
- AI-powered research using Groq's compound-beta-mini model
- Real-time information gathering
- Interactive research mode
- Streamlined responses

**Usage:**
```bash
# Single query
python groq_research.py "What are the latest SEO trends?"

# Interactive mode
python groq_research.py
```

## 📊 Key Metrics & Analysis

### GSC Analysis Outputs:
- **Rising Stars**: Keywords improving in position
- **Fading Giants**: Keywords declining in position  
- **Striking Distance**: Keywords in positions 11-20
- **SERP Features**: Video carousels, PAA, image packs
- **Top Keywords**: Performance over 90 days

### GA4 Analysis Outputs:
- **Dwell Time Score**: Composite engagement metric
- **Scroll Depth**: User scroll behavior analysis
- **Engagement Rate**: Session quality metrics
- **Performance Tiers**: Excellent/Good/Average/Poor
- **Language Analysis**: Multi-language performance

## 🎯 Optimization Workflow

### For Feature Pages:
1. **Research Phase**: GSC analysis + AI research
2. **Strategy Phase**: Keyword prioritization + SERP analysis
3. **Content Phase**: H1/title optimization + structure
4. **Technical Phase**: Meta optimization + internal linking
5. **Monitoring Phase**: Performance tracking + iteration

### For Blog Posts:
1. **Cannibalization Check**: Ensure no content conflicts
2. **Research Phase**: Comprehensive topic research
3. **Content Creation**: Structured blog post with FAQ
4. **SEO Optimization**: Title, meta, internal links
5. **Performance Tracking**: Monitor rankings and engagement

## 🔧 Configuration

### Environment Variables (.env):
```bash
GROQ_API_KEY=your_api_key
GA4_PROPERTY_ID=your_property_id
GSC_SITE_URL=https://yourdomain.com/  # Optional
```

### Credential Files:
- `gsc_credentials.json`: Google Search Console service account
- `ga4_credentials.json`: Google Analytics service account

## 📈 Performance Targets

Based on the playbooks, aim for:
- **CTR**: >8% from search impressions
- **Rankings**: Top 1-5 for primary keywords
- **Content Length**: 2000+ words for competitive topics
- **Engagement**: >3 minutes average time on page
- **Conversion**: >3% traffic to trial signup

## 🚨 Troubleshooting

### Common Issues:

1. **Authentication Errors**:
   - Verify credential files are properly formatted JSON
   - Check service account permissions
   - Ensure APIs are enabled in Google Cloud Console

2. **No Data Found**:
   - Verify site URL format (include https://)
   - Check date ranges (GSC has 3-day delay)
   - Ensure sufficient traffic for analysis

3. **API Rate Limits**:
   - Groq has generous free tier limits
   - GSC API has daily quotas
   - GA4 API has request limits

### Getting Help:
- Check the playbooks for detailed workflows
- Verify all API keys and credentials
- Test individual components first

## 🎉 Success Metrics

This system has been proven to scale content to nearly a million clicks per month by:
- Automating research and analysis
- Data-driven content decisions
- AI-enhanced optimization
- Continuous performance monitoring

## 📝 License

MIT License - Feel free to use and modify for your projects.

---

**Ready to scale your content? Start with the setup script and follow the playbooks! 🚀**
