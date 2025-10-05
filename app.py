#!/usr/bin/env python3
"""
SEO Agent Web Dashboard - Flask Backend API
===========================================
Advanced web interface for the SEO Agent project with interactive charts,
data visualization, export capabilities, and user management.
"""

from flask import Flask, request, jsonify, render_template, session, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import subprocess
import json
import os
import sys
from datetime import datetime, timedelta
import pandas as pd
import io
import base64
from functools import wraps
import threading
import queue
import time

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'seo-agent-dashboard-2025'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///seo_agent.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User model
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_admin = db.Column(db.Boolean, default=False)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

# Analysis results model
class AnalysisResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    analysis_type = db.Column(db.String(50), nullable=False)  # 'gsc', 'groq', 'ga4'
    query = db.Column(db.String(500), nullable=False)
    results = db.Column(db.Text, nullable=False)  # JSON string
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='completed')  # 'running', 'completed', 'failed'

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# Utility functions
def run_seo_tool(tool_name, args, user_id):
    """Run SEO tools in background and store results"""
    try:
        if tool_name == 'groq':
            result = subprocess.run([
                sys.executable, 'groq_research.py', args['query']
            ], capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0:
                output = result.stdout + result.stderr
                return {
                    'status': 'success',
                    'data': output,
                    'type': 'text'
                }
            else:
                return {
                    'status': 'error',
                    'message': result.stderr
                }
                
        elif tool_name == 'gsc':
            if args['mode'] == 'query':
                result = subprocess.run([
                    sys.executable, 'advanced_gsc_analyzer.py', '--query', args['query']
                ], capture_output=True, text=True, timeout=120)
            else:
                result = subprocess.run([
                    sys.executable, 'advanced_gsc_analyzer.py', '--page', args['page']
                ], capture_output=True, text=True, timeout=120)
            
            if result.returncode == 0:
                output = result.stdout
                # Parse GSC output for structured data
                parsed_data = parse_gsc_output(output)
                return {
                    'status': 'success',
                    'data': parsed_data,
                    'type': 'structured'
                }
            else:
                return {
                    'status': 'error',
                    'message': result.stderr
                }
                
        elif tool_name == 'ga4':
            result = subprocess.run([
                'node', 'ga4-dwell-time-analyzer.js', args.get('page', '')
            ], capture_output=True, text=True, timeout=120)
            
            if result.returncode == 0:
                output = result.stdout
                parsed_data = parse_ga4_output(output)
                return {
                    'status': 'success',
                    'data': parsed_data,
                    'type': 'structured'
                }
            else:
                return {
                    'status': 'error',
                    'message': result.stderr
                }
                
    except subprocess.TimeoutExpired:
        return {
            'status': 'error',
            'message': 'Analysis timed out'
        }
    except Exception as e:
        return {
            'status': 'error',
            'message': str(e)
        }

def parse_gsc_output(output):
    """Parse GSC analyzer output into structured data"""
    lines = output.split('\n')
    data = {
        'pages': [],
        'summary': {},
        'raw_output': output
    }
    
    # Extract page data
    in_pages_section = False
    for line in lines:
        if 'Page URL' in line and 'Clicks' in line:
            in_pages_section = True
            continue
        elif in_pages_section and line.strip() and not line.startswith('-'):
            parts = line.split()
            if len(parts) >= 4:
                try:
                    page_data = {
                        'url': parts[0],
                        'clicks': int(parts[1]) if parts[1].isdigit() else 0,
                        'impressions': int(parts[2]) if parts[2].isdigit() else 0,
                        'ctr': float(parts[3].replace('%', '')) if '%' in parts[3] else 0,
                        'position': float(parts[4]) if len(parts) > 4 else 0
                    }
                    data['pages'].append(page_data)
                except (ValueError, IndexError):
                    continue
    
    return data

def parse_ga4_output(output):
    """Parse GA4 analyzer output into structured data"""
    data = {
        'pages': [],
        'metrics': {},
        'raw_output': output
    }
    
    # Basic parsing - can be enhanced based on actual GA4 output format
    lines = output.split('\n')
    for line in lines:
        if 'dwell time' in line.lower() or 'engagement' in line.lower():
            data['metrics']['summary'] = line.strip()
    
    return data

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists')
            return render_template('register.html')
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        login_user(user)
        return redirect(url_for('dashboard'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/groq-research', methods=['POST'])
@login_required
def groq_research():
    data = request.get_json()
    query = data.get('query', '')
    
    if not query:
        return jsonify({'error': 'Query is required'}), 400
    
    result = run_seo_tool('groq', {'query': query}, current_user.id)
    
    # Save to database
    analysis = AnalysisResult(
        user_id=current_user.id,
        analysis_type='groq',
        query=query,
        results=json.dumps(result)
    )
    db.session.add(analysis)
    db.session.commit()
    
    return jsonify(result)

@app.route('/api/gsc-analysis', methods=['POST'])
@login_required
def gsc_analysis():
    data = request.get_json()
    mode = data.get('mode', 'query')  # 'query' or 'page'
    query = data.get('query', '')
    page = data.get('page', '')
    
    if mode == 'query' and not query:
        return jsonify({'error': 'Query is required'}), 400
    if mode == 'page' and not page:
        return jsonify({'error': 'Page is required'}), 400
    
    args = {'query': query} if mode == 'query' else {'page': page}
    args['mode'] = mode
    
    result = run_seo_tool('gsc', args, current_user.id)
    
    # Save to database
    analysis = AnalysisResult(
        user_id=current_user.id,
        analysis_type='gsc',
        query=query or page,
        results=json.dumps(result)
    )
    db.session.add(analysis)
    db.session.commit()
    
    return jsonify(result)

@app.route('/api/ga4-analysis', methods=['POST'])
@login_required
def ga4_analysis():
    data = request.get_json()
    page = data.get('page', '')
    
    result = run_seo_tool('ga4', {'page': page}, current_user.id)
    
    # Save to database
    analysis = AnalysisResult(
        user_id=current_user.id,
        analysis_type='ga4',
        query=page or 'all_pages',
        results=json.dumps(result)
    )
    db.session.add(analysis)
    db.session.commit()
    
    return jsonify(result)

@app.route('/api/history')
@login_required
def get_history():
    analyses = db.session.query(AnalysisResult).filter_by(user_id=current_user.id).order_by(AnalysisResult.created_at.desc()).limit(50).all()
    
    history = []
    for analysis in analyses:
        try:
            results = json.loads(analysis.results)
            history.append({
                'id': analysis.id,
                'type': analysis.analysis_type,
                'query': analysis.query,
                'status': analysis.status,
                'created_at': analysis.created_at.isoformat(),
                'summary': results.get('data', '')[:200] + '...' if len(str(results.get('data', ''))) > 200 else results.get('data', '')
            })
        except:
            continue
    
    return jsonify(history)

@app.route('/api/export/<int:analysis_id>')
@login_required
def export_analysis(analysis_id):
    analysis = db.session.query(AnalysisResult).filter_by(id=analysis_id, user_id=current_user.id).first()
    
    if not analysis:
        return jsonify({'error': 'Analysis not found'}), 404
    
    try:
        results = json.loads(analysis.results)
        
        if analysis.analysis_type == 'gsc' and results.get('type') == 'structured':
            # Export as CSV
            df = pd.DataFrame(results['data']['pages'])
            output = io.StringIO()
            df.to_csv(output, index=False)
            output.seek(0)
            
            return jsonify({
                'data': output.getvalue(),
                'filename': f'gsc_analysis_{analysis_id}.csv',
                'type': 'csv'
            })
        else:
            # Export as text
            return jsonify({
                'data': results.get('data', ''),
                'filename': f'{analysis.analysis_type}_analysis_{analysis_id}.txt',
                'type': 'text'
            })
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats')
@login_required
def get_stats():
    # Get user statistics
    total_analyses = db.session.query(AnalysisResult).filter_by(user_id=current_user.id).count()
    groq_count = db.session.query(AnalysisResult).filter_by(user_id=current_user.id, analysis_type='groq').count()
    gsc_count = db.session.query(AnalysisResult).filter_by(user_id=current_user.id, analysis_type='gsc').count()
    ga4_count = db.session.query(AnalysisResult).filter_by(user_id=current_user.id, analysis_type='ga4').count()
    
    # Get recent activity
    recent_analyses = db.session.query(AnalysisResult).filter_by(user_id=current_user.id).order_by(AnalysisResult.created_at.desc()).limit(10).all()
    
    # AI Agent statistics
    ai_agent_stats = get_ai_agent_stats()
    
    return jsonify({
        'total_analyses': total_analyses,
        'groq_count': groq_count,
        'gsc_count': gsc_count,
        'ga4_count': ga4_count,
        'recent_analyses': [
            {
                'type': a.analysis_type,
                'query': a.query,
                'created_at': a.created_at.isoformat()
            } for a in recent_analyses
        ],
        'ai_agents': ai_agent_stats
    })

def get_ai_agent_stats():
    """Get AI Agent statistics."""
    try:
        # Check if AI agents are available
        ai_agents_path = os.path.join(os.getcwd(), 'ai_agents')
        if not os.path.exists(ai_agents_path):
            return {
                'status': 'not_configured',
                'agents_available': 0,
                'workflows_completed': 0,
                'automation_enabled': False
            }
        
        # Check workflow history
        workflow_history_file = os.path.join(ai_agents_path, 'ai_agents_workflow_history.json')
        workflows_completed = 0
        if os.path.exists(workflow_history_file):
            with open(workflow_history_file, 'r') as f:
                workflow_history = json.load(f)
                workflows_completed = len(workflow_history)
        
        return {
            'status': 'active',
            'agents_available': 3,  # Landing Page, Blog, Orchestrator
            'workflows_completed': workflows_completed,
            'automation_enabled': True,
            'last_workflow': workflow_history[-1]['timestamp'] if workflows_completed > 0 else None
        }
    except Exception as e:
        return {
            'status': 'error',
            'error': str(e),
            'agents_available': 0,
            'workflows_completed': 0,
            'automation_enabled': False
        }

# AI Agent routes
@app.route('/api/ai-agents/run-workflow', methods=['POST'])
@login_required
def run_ai_workflow():
    """Run AI Agent workflow."""
    try:
        data = request.get_json()
        workflow_type = data.get('workflow_type', 'full')
        domain = data.get('domain', 'dubaicosmeticsurgery.com')
        
        # Run AI Agent workflow
        result = subprocess.run([
            sys.executable, 'ai_agents/ai_agent_orchestrator.py', 'run', workflow_type
        ], capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            return jsonify({
                'status': 'success',
                'message': f'AI workflow {workflow_type} completed successfully',
                'output': result.stdout
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'AI workflow failed',
                'error': result.stderr
            }), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai-agents/status')
@login_required
def get_ai_agent_status():
    """Get AI Agent status."""
    try:
        result = subprocess.run([
            sys.executable, 'ai_agents/ai_agent_orchestrator.py', 'status'
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            return jsonify({
                'status': 'success',
                'output': result.stdout
            })
        else:
            return jsonify({
                'status': 'error',
                'error': result.stderr
            }), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai-agents/report')
@login_required
def get_ai_agent_report():
    """Get AI Agent performance report."""
    try:
        result = subprocess.run([
            sys.executable, 'ai_agents/ai_agent_orchestrator.py', 'report'
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            return jsonify({
                'status': 'success',
                'output': result.stdout
            })
        else:
            return jsonify({
                'status': 'error',
                'error': result.stderr
            }), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai-agents/workflows')
@login_required
def get_ai_workflows():
    """Get AI Agent workflow history."""
    try:
        workflow_history_file = os.path.join('ai_agents', 'ai_agents_workflow_history.json')
        
        if os.path.exists(workflow_history_file):
            with open(workflow_history_file, 'r') as f:
                workflows = json.load(f)
            
            # Calculate metrics
            total_workflows = len(workflows)
            successful_workflows = sum(1 for w in workflows if w.get('status') == 'completed')
            total_optimizations = sum(w.get('optimizations_completed', 0) for w in workflows)
            total_content = sum(w.get('content_created', 0) for w in workflows)
            total_prs = sum(w.get('prs_created', 0) for w in workflows)
            
            return jsonify({
                'status': 'success',
                'workflows': workflows[-10:],  # Last 10 workflows
                'metrics': {
                    'total_workflows': total_workflows,
                    'success_rate': (successful_workflows/total_workflows*100) if total_workflows > 0 else 0,
                    'total_optimizations': total_optimizations,
                    'total_content_created': total_content,
                    'total_prs_created': total_prs
                }
            })
        else:
            return jsonify({
                'status': 'success',
                'workflows': [],
                'metrics': {
                    'total_workflows': 0,
                    'success_rate': 0,
                    'total_optimizations': 0,
                    'total_content_created': 0,
                    'total_prs_created': 0
                }
            })
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai-agents/optimizations')
@login_required
def get_ai_optimizations():
    """Get AI Agent optimization details."""
    try:
        optimization_files = [
            'ai_agents/landing_page_optimizations.json',
            'ai_agents/blog_content_results.json',
            'ai_agents/optimization_history.json'
        ]
        
        optimizations = []
        
        for file_path in optimization_files:
            if os.path.exists(file_path):
                with open(file_path, 'r') as f:
                    data = json.load(f)
                
                if isinstance(data, list):
                    optimizations.extend(data)
                else:
                    optimizations.append(data)
        
        return jsonify({
            'status': 'success',
            'optimizations': optimizations[-20:],  # Last 20 optimizations
            'total_count': len(optimizations)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Admin routes
@app.route('/admin')
@login_required
def admin():
    if not current_user.is_admin:
        flash('Access denied')
        return redirect(url_for('dashboard'))
    
    users = db.session.query(User).all()
    analyses = db.session.query(AnalysisResult).order_by(AnalysisResult.created_at.desc()).limit(100).all()
    
    return render_template('admin.html', users=users, analyses=analyses)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Create admin user if it doesn't exist
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            admin = User(username='admin', email='admin@seoagent.com', is_admin=True)
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("Admin user created: username='admin', password='admin123'")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
