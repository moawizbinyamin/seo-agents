#!/usr/bin/env python3
"""
AI Agent Monitoring and Reporting System
View all actions, optimizations, and performance metrics
"""

import os
import json
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Any

def view_ai_agent_actions():
    """View all AI Agent actions and optimizations"""
    
    print("🤖 AI AGENT MONITORING DASHBOARD")
    print("=" * 60)
    
    # Check workflow history
    workflow_history_file = 'ai_agents/ai_agents_workflow_history.json'
    
    if os.path.exists(workflow_history_file):
        with open(workflow_history_file, 'r') as f:
            workflow_history = json.load(f)
        
        print(f"📊 Total Workflows Completed: {len(workflow_history)}")
        print("\n🎯 Recent Workflows:")
        print("-" * 50)
        
        for i, workflow in enumerate(workflow_history[-5:], 1):  # Show last 5
            print(f"\n{i}. Workflow ID: {workflow.get('workflow_id', 'N/A')}")
            print(f"   Type: {workflow.get('workflow_type', 'N/A')}")
            print(f"   Domain: {workflow.get('domain', 'N/A')}")
            print(f"   Status: {workflow.get('status', 'N/A')}")
            print(f"   Started: {workflow.get('start_time', 'N/A')}")
            print(f"   Duration: {workflow.get('duration', 'N/A')}")
            print(f"   Optimizations: {workflow.get('optimizations_completed', 0)}")
            print(f"   Content Created: {workflow.get('content_created', 0)}")
            print(f"   PRs Created: {workflow.get('prs_created', 0)}")
            
            if workflow.get('errors'):
                print(f"   ⚠️ Errors: {len(workflow['errors'])}")
                for error in workflow['errors'][:2]:  # Show first 2 errors
                    print(f"      - {error}")
    else:
        print("📊 No workflow history found. Run some workflows first!")
    
    return workflow_history if os.path.exists(workflow_history_file) else []

def view_optimization_details():
    """View detailed optimization results"""
    
    print("\n🔧 OPTIMIZATION DETAILS")
    print("=" * 60)
    
    # Check for optimization results
    optimization_files = [
        'ai_agents/landing_page_optimizations.json',
        'ai_agents/blog_content_results.json',
        'ai_agents/optimization_history.json'
    ]
    
    for file_path in optimization_files:
        if os.path.exists(file_path):
            print(f"\n📁 {file_path}:")
            with open(file_path, 'r') as f:
                data = json.load(f)
            
            if isinstance(data, list):
                print(f"   Total Records: {len(data)}")
                for i, record in enumerate(data[-3:], 1):  # Show last 3
                    print(f"   {i}. {record.get('page_url', record.get('title', 'Unknown'))}")
                    print(f"      Score: {record.get('optimization_score', record.get('seo_score', 'N/A'))}")
                    print(f"      Status: {record.get('status', 'N/A')}")
            else:
                print(f"   Data: {json.dumps(data, indent=2)[:200]}...")
        else:
            print(f"📁 {file_path}: Not found")

def view_performance_metrics():
    """View AI Agent performance metrics"""
    
    print("\n📈 PERFORMANCE METRICS")
    print("=" * 60)
    
    # Calculate metrics from workflow history
    workflow_history_file = 'ai_agents/ai_agents_workflow_history.json'
    
    if os.path.exists(workflow_history_file):
        with open(workflow_history_file, 'r') as f:
            workflows = json.load(f)
        
        # Calculate metrics
        total_workflows = len(workflows)
        successful_workflows = sum(1 for w in workflows if w.get('status') == 'completed')
        total_optimizations = sum(w.get('optimizations_completed', 0) for w in workflows)
        total_content = sum(w.get('content_created', 0) for w in workflows)
        total_prs = sum(w.get('prs_created', 0) for w in workflows)
        
        # Calculate average scores
        scores = []
        for workflow in workflows:
            if 'optimization_scores' in workflow:
                scores.extend(workflow['optimization_scores'])
        
        avg_score = sum(scores) / len(scores) if scores else 0
        
        print(f"📊 Overall Performance:")
        print(f"   Total Workflows: {total_workflows}")
        print(f"   Success Rate: {(successful_workflows/total_workflows*100):.1f}%" if total_workflows > 0 else "   Success Rate: 0%")
        print(f"   Total Optimizations: {total_optimizations}")
        print(f"   Total Content Created: {total_content}")
        print(f"   Total PRs Created: {total_prs}")
        print(f"   Average Optimization Score: {avg_score:.1f}")
        
        # Recent activity
        recent_workflows = [w for w in workflows if w.get('start_time')]
        if recent_workflows:
            print(f"\n📅 Recent Activity:")
            for workflow in recent_workflows[-3:]:
                print(f"   • {workflow.get('workflow_type', 'Unknown')} - {workflow.get('domain', 'Unknown')}")
                print(f"     {workflow.get('start_time', 'Unknown time')}")

def view_real_time_status():
    """View real-time AI Agent status"""
    
    print("\n⚡ REAL-TIME STATUS")
    print("=" * 60)
    
    # Check if orchestrator is running
    try:
        from ai_agents.ai_agent_orchestrator import AIAgentOrchestrator
        orchestrator = AIAgentOrchestrator()
        status = orchestrator.get_workflow_status()
        
        print(f"🤖 AI Agents Status:")
        print(f"   Agents Initialized: {status.get('agents_initialized', 0)}")
        print(f"   Total Workflows: {status.get('total_workflows', 0)}")
        print(f"   Scheduled Jobs: {status.get('scheduled_jobs', 0)}")
        print(f"   Automation Enabled: {status.get('automation_enabled', False)}")
        
    except Exception as e:
        print(f"❌ Error getting status: {e}")
    
    # Check configuration
    config_file = 'ai_agents/ai_agents_config.json'
    if os.path.exists(config_file):
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        print(f"\n⚙️ Configuration:")
        print(f"   Target Domains: {len(config.get('target_domains', []))}")
        print(f"   Auto Create PRs: {config.get('automation_settings', {}).get('auto_create_prs', False)}")
        print(f"   Max Concurrent: {config.get('automation_settings', {}).get('max_concurrent_workflows', 0)}")

def generate_optimization_report():
    """Generate comprehensive optimization report"""
    
    print("\n📋 OPTIMIZATION REPORT")
    print("=" * 60)
    
    # Get workflow history
    workflow_history_file = 'ai_agents/ai_agents_workflow_history.json'
    
    if not os.path.exists(workflow_history_file):
        print("❌ No workflow history found. Run some workflows first!")
        return
    
    with open(workflow_history_file, 'r') as f:
        workflows = json.load(f)
    
    # Generate report
    report = {
        "report_generated": datetime.now().isoformat(),
        "total_workflows": len(workflows),
        "workflows_by_type": {},
        "domains_processed": set(),
        "total_optimizations": 0,
        "total_content_created": 0,
        "total_prs_created": 0,
        "average_scores": [],
        "recent_activity": []
    }
    
    for workflow in workflows:
        # Count by type
        workflow_type = workflow.get('workflow_type', 'unknown')
        report["workflows_by_type"][workflow_type] = report["workflows_by_type"].get(workflow_type, 0) + 1
        
        # Collect domains
        domain = workflow.get('domain', 'unknown')
        report["domains_processed"].add(domain)
        
        # Sum totals
        report["total_optimizations"] += workflow.get('optimizations_completed', 0)
        report["total_content_created"] += workflow.get('content_created', 0)
        report["total_prs_created"] += workflow.get('prs_created', 0)
        
        # Collect scores
        if 'optimization_scores' in workflow:
            report["average_scores"].extend(workflow['optimization_scores'])
        
        # Recent activity
        if workflow.get('start_time'):
            report["recent_activity"].append({
                "type": workflow_type,
                "domain": domain,
                "time": workflow.get('start_time'),
                "status": workflow.get('status')
            })
    
    # Convert set to list for JSON serialization
    report["domains_processed"] = list(report["domains_processed"])
    report["average_score"] = sum(report["average_scores"]) / len(report["average_scores"]) if report["average_scores"] else 0
    
    # Save report
    report_file = f'ai_agents/optimization_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
    with open(report_file, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"📊 Report Generated: {report_file}")
    print(f"   Total Workflows: {report['total_workflows']}")
    print(f"   Domains Processed: {len(report['domains_processed'])}")
    print(f"   Total Optimizations: {report['total_optimizations']}")
    print(f"   Total Content Created: {report['total_content_created']}")
    print(f"   Total PRs Created: {report['total_prs_created']}")
    print(f"   Average Score: {report['average_score']:.1f}")
    
    return report

def show_monitoring_commands():
    """Show commands for monitoring AI Agent system"""
    
    print("\n🛠️ MONITORING COMMANDS")
    print("=" * 60)
    
    print("📊 View AI Agent Actions:")
    print("   python monitor_ai_agents.py")
    
    print("\n🌐 Web Dashboard:")
    print("   python app.py")
    print("   Then visit: http://localhost:5000")
    print("   Login: admin / admin123")
    
    print("\n⚡ Real-time Status:")
    print("   python ai_agents/ai_agent_orchestrator.py status")
    
    print("\n📋 Generate Report:")
    print("   python monitor_ai_agents.py --report")
    
    print("\n🔄 Run Workflows:")
    print("   python ai_agents/ai_agent_orchestrator.py run landing_pages")
    print("   python ai_agents/ai_agent_orchestrator.py run blog_content")
    print("   python ai_agents/ai_agent_orchestrator.py run full")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='AI Agent Monitoring System')
    parser.add_argument('--report', action='store_true', help='Generate optimization report')
    parser.add_argument('--status', action='store_true', help='Show real-time status')
    parser.add_argument('--actions', action='store_true', help='Show all actions')
    
    args = parser.parse_args()
    
    if args.report:
        generate_optimization_report()
    elif args.status:
        view_real_time_status()
    elif args.actions:
        view_ai_agent_actions()
    else:
        # Show everything
        view_ai_agent_actions()
        view_optimization_details()
        view_performance_metrics()
        view_real_time_status()
        show_monitoring_commands()

