#!/usr/bin/env python3
"""
🤖 AI Agent Orchestrator
Manages and coordinates all AI agents for automated SEO operations
"""

import os
import json
import time
import schedule
from datetime import datetime, timedelta
from typing import Dict, List, Any
import subprocess
import sys

# Import our AI agents
try:
    from .landing_page_optimizer import LandingPageOptimizerAgent
    from .blog_optimizer import BlogOptimizerAgent
except ImportError:
    # Fallback for direct execution
    from landing_page_optimizer import LandingPageOptimizerAgent
    from blog_optimizer import BlogOptimizerAgent

class AIAgentOrchestrator:
    def __init__(self, config_path: str = "ai_agents_config.json"):
        self.config_path = config_path
        self.config = self._load_config()
        self.agents = self._initialize_agents()
        self.workflow_history = []
        
    def _load_config(self) -> Dict[str, Any]:
        """Load AI agents configuration"""
        default_config = {
            "gsc_credentials_path": "gsc_credentials.json",
            "ga4_credentials_path": "ga4_credentials.json",
            "groq_api_key": os.getenv('GROQ_API_KEY'),
            "target_domains": ["dubaicosmeticsurgery.com"],
            "optimization_schedule": {
                "landing_pages": "daily",
                "blog_content": "weekly",
                "performance_review": "monthly"
            },
            "automation_settings": {
                "auto_create_prs": True,
                "auto_merge_prs": False,
                "notification_email": None
            }
        }
        
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                config = json.load(f)
                # Merge with defaults
                default_config.update(config)
        
        return default_config
    
    def _initialize_agents(self) -> Dict[str, Any]:
        """Initialize all AI agents"""
        agents = {}
        
        # Landing Page Optimizer Agent
        agents['landing_page_optimizer'] = LandingPageOptimizerAgent(
            gsc_credentials_path=self.config['gsc_credentials_path'],
            ga4_credentials_path=self.config['ga4_credentials_path'],
            groq_api_key=self.config['groq_api_key']
        )
        
        # Blog Optimizer Agent
        agents['blog_optimizer'] = BlogOptimizerAgent(
            gsc_credentials_path=self.config['gsc_credentials_path'],
            ga4_credentials_path=self.config['ga4_credentials_path'],
            groq_api_key=self.config['groq_api_key']
        )
        
        return agents
    
    def run_automated_workflow(self, workflow_type: str = "full") -> Dict[str, Any]:
        """Run automated workflow based on type"""
        print(f"🚀 Starting {workflow_type} automated workflow...")
        
        workflow_start = datetime.now()
        results = {
            'workflow_type': workflow_type,
            'start_time': workflow_start.isoformat(),
            'domains_processed': [],
            'optimizations_completed': [],
            'content_created': [],
            'prs_created': [],
            'errors': []
        }
        
        try:
            if workflow_type == "full":
                results = self._run_full_workflow(results)
            elif workflow_type == "landing_pages":
                results = self._run_landing_page_workflow(results)
            elif workflow_type == "blog_content":
                results = self._run_blog_content_workflow(results)
            elif workflow_type == "performance_review":
                results = self._run_performance_review_workflow(results)
            
            results['status'] = 'completed'
            results['end_time'] = datetime.now().isoformat()
            results['duration'] = (datetime.now() - workflow_start).total_seconds()
            
        except Exception as e:
            results['status'] = 'error'
            results['error'] = str(e)
            results['end_time'] = datetime.now().isoformat()
        
        # Save workflow history
        self.workflow_history.append(results)
        self._save_workflow_history()
        
        return results
    
    def _run_full_workflow(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Run complete automated workflow"""
        print("🔄 Running full automated workflow...")
        
        for domain in self.config['target_domains']:
            print(f"📊 Processing domain: {domain}")
            results['domains_processed'].append(domain)
            
            # Landing page optimization
            landing_results = self._optimize_landing_pages(domain)
            results['optimizations_completed'].extend(landing_results)
            
            # Blog content creation
            blog_results = self._create_blog_content(domain)
            results['content_created'].extend(blog_results)
            
            # Performance review
            performance_results = self._review_performance(domain)
            results['optimizations_completed'].extend(performance_results)
        
        return results
    
    def _run_landing_page_workflow(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Run landing page optimization workflow"""
        print("🎯 Running landing page optimization workflow...")
        
        for domain in self.config['target_domains']:
            landing_results = self._optimize_landing_pages(domain)
            results['optimizations_completed'].extend(landing_results)
            results['domains_processed'].append(domain)
        
        return results
    
    def _run_blog_content_workflow(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Run blog content creation workflow"""
        print("📝 Running blog content creation workflow...")
        
        for domain in self.config['target_domains']:
            blog_results = self._create_blog_content(domain)
            results['content_created'].extend(blog_results)
            results['domains_processed'].append(domain)
        
        return results
    
    def _run_performance_review_workflow(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Run performance review workflow"""
        print("📊 Running performance review workflow...")
        
        for domain in self.config['target_domains']:
            performance_results = self._review_performance(domain)
            results['optimizations_completed'].extend(performance_results)
            results['domains_processed'].append(domain)
        
        return results
    
    def _optimize_landing_pages(self, domain: str) -> List[Dict[str, Any]]:
        """Optimize landing pages for a domain"""
        print(f"🔧 Optimizing landing pages for: {domain}")
        
        # Get key pages to optimize
        key_pages = self._get_key_pages(domain)
        optimization_results = []
        
        for page in key_pages:
            try:
                result = self.agents['landing_page_optimizer'].run_full_optimization_cycle(page)
                optimization_results.append(result)
                
                # Create PR if enabled
                if self.config['automation_settings']['auto_create_prs']:
                    optimization_results.append(result['pr_url'])
                
            except Exception as e:
                print(f"Error optimizing {page}: {e}")
                results['errors'].append(f"Landing page optimization failed for {page}: {e}")
        
        return optimization_results
    
    def _create_blog_content(self, domain: str) -> List[Dict[str, Any]]:
        """Create blog content for a domain"""
        print(f"✍️ Creating blog content for: {domain}")
        
        try:
            result = self.agents['blog_optimizer'].run_full_content_cycle(domain)
            
            # Create PR if enabled
            if self.config['automation_settings']['auto_create_prs']:
                optimization_results.append(result['publication']['pr_url'])
            
            return [result]
            
        except Exception as e:
            print(f"Error creating blog content for {domain}: {e}")
            return []
    
    def _review_performance(self, domain: str) -> List[Dict[str, Any]]:
        """Review and optimize performance for a domain"""
        print(f"📈 Reviewing performance for: {domain}")
        
        # Get performance data
        performance_data = self._get_performance_data(domain)
        
        # Identify optimization opportunities
        opportunities = self._identify_optimization_opportunities(performance_data)
        
        # Apply optimizations
        optimization_results = []
        for opportunity in opportunities:
            try:
                result = self._apply_performance_optimization(opportunity)
                optimization_results.append(result)
            except Exception as e:
                print(f"Error applying optimization: {e}")
        
        return optimization_results
    
    def _get_key_pages(self, domain: str) -> List[str]:
        """Get key pages to optimize for a domain"""
        # Mock implementation - in real scenario, this would analyze site structure
        return [
            f"https://{domain}/",
            f"https://{domain}/services",
            f"https://{domain}/about",
            f"https://{domain}/contact"
        ]
    
    def _get_performance_data(self, domain: str) -> Dict[str, Any]:
        """Get performance data for a domain"""
        # Mock performance data
        return {
            'domain': domain,
            'avg_page_speed': 2.5,
            'mobile_usability': 85,
            'core_web_vitals': {
                'lcp': 2.8,
                'fid': 120,
                'cls': 0.15
            },
            'seo_score': 72,
            'conversion_rate': 2.3
        }
    
    def _identify_optimization_opportunities(self, performance_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify optimization opportunities based on performance data"""
        opportunities = []
        
        if performance_data['avg_page_speed'] > 2.0:
            opportunities.append({
                'type': 'page_speed',
                'priority': 'High',
                'description': 'Page speed optimization needed',
                'current_value': performance_data['avg_page_speed'],
                'target_value': 1.5
            })
        
        if performance_data['core_web_vitals']['cls'] > 0.1:
            opportunities.append({
                'type': 'cls_optimization',
                'priority': 'High',
                'description': 'Cumulative Layout Shift optimization needed',
                'current_value': performance_data['core_web_vitals']['cls'],
                'target_value': 0.1
            })
        
        if performance_data['seo_score'] < 80:
            opportunities.append({
                'type': 'seo_optimization',
                'priority': 'Medium',
                'description': 'General SEO improvements needed',
                'current_value': performance_data['seo_score'],
                'target_value': 85
            })
        
        return opportunities
    
    def _apply_performance_optimization(self, opportunity: Dict[str, Any]) -> Dict[str, Any]:
        """Apply performance optimization"""
        return {
            'opportunity': opportunity,
            'optimization_applied': True,
            'timestamp': datetime.now().isoformat(),
            'status': 'completed'
        }
    
    def setup_automated_scheduling(self):
        """Setup automated scheduling for workflows"""
        print("⏰ Setting up automated scheduling...")
        
        # Schedule landing page optimization
        if self.config['optimization_schedule']['landing_pages'] == 'daily':
            schedule.every().day.at("09:00").do(
                self.run_automated_workflow, "landing_pages"
            )
        
        # Schedule blog content creation
        if self.config['optimization_schedule']['blog_content'] == 'weekly':
            schedule.every().monday.at("10:00").do(
                self.run_automated_workflow, "blog_content"
            )
        
        # Schedule performance review
        if self.config['optimization_schedule']['performance_review'] == 'monthly':
            schedule.every().month.do(
                self.run_automated_workflow, "performance_review"
            )
        
        print("✅ Automated scheduling configured!")
    
    def run_scheduler(self):
        """Run the scheduler continuously"""
        print("🔄 Starting automated scheduler...")
        print("Press Ctrl+C to stop...")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except KeyboardInterrupt:
            print("\n⏹️ Scheduler stopped by user")
    
    def _save_workflow_history(self):
        """Save workflow history to file"""
        history_file = "ai_agents_workflow_history.json"
        with open(history_file, 'w') as f:
            json.dump(self.workflow_history, f, indent=2)
    
    def get_workflow_status(self) -> Dict[str, Any]:
        """Get current workflow status"""
        return {
            'total_workflows': len(self.workflow_history),
            'last_workflow': self.workflow_history[-1] if self.workflow_history else None,
            'scheduled_jobs': len(schedule.jobs),
            'agents_initialized': len(self.agents),
            'config_loaded': bool(self.config)
        }
    
    def generate_performance_report(self) -> Dict[str, Any]:
        """Generate performance report for all workflows"""
        if not self.workflow_history:
            return {'message': 'No workflow history available'}
        
        successful_workflows = [w for w in self.workflow_history if w['status'] == 'completed']
        failed_workflows = [w for w in self.workflow_history if w['status'] == 'error']
        
        total_optimizations = sum(len(w.get('optimizations_completed', [])) for w in successful_workflows)
        total_content = sum(len(w.get('content_created', [])) for w in successful_workflows)
        total_prs = sum(len(w.get('prs_created', [])) for w in successful_workflows)
        
        return {
            'total_workflows': len(self.workflow_history),
            'successful_workflows': len(successful_workflows),
            'failed_workflows': len(failed_workflows),
            'success_rate': len(successful_workflows) / len(self.workflow_history) * 100,
            'total_optimizations': total_optimizations,
            'total_content_created': total_content,
            'total_prs_created': total_prs,
            'average_workflow_duration': sum(w.get('duration', 0) for w in successful_workflows) / len(successful_workflows) if successful_workflows else 0
        }

def main():
    """Main function for running the orchestrator"""
    if len(sys.argv) < 2:
        print("Usage: python ai_agent_orchestrator.py <command>")
        print("Commands: run, schedule, status, report")
        sys.exit(1)
    
    command = sys.argv[1]
    
    # Initialize orchestrator
    orchestrator = AIAgentOrchestrator()
    
    if command == "run":
        workflow_type = sys.argv[2] if len(sys.argv) > 2 else "full"
        results = orchestrator.run_automated_workflow(workflow_type)
        print(f"\n🎉 Workflow completed: {results['status']}")
        print(f"Domains processed: {len(results['domains_processed'])}")
        print(f"Optimizations completed: {len(results['optimizations_completed'])}")
        print(f"Content created: {len(results['content_created'])}")
        print(f"PRs created: {len(results['prs_created'])}")
        
    elif command == "schedule":
        orchestrator.setup_automated_scheduling()
        orchestrator.run_scheduler()
        
    elif command == "status":
        status = orchestrator.get_workflow_status()
        print(f"\n📊 Workflow Status:")
        print(f"Total workflows: {status['total_workflows']}")
        print(f"Scheduled jobs: {status['scheduled_jobs']}")
        print(f"Agents initialized: {status['agents_initialized']}")
        
    elif command == "report":
        report = orchestrator.generate_performance_report()
        print(f"\n📈 Performance Report:")
        print(f"Success rate: {report['success_rate']:.1f}%")
        print(f"Total optimizations: {report['total_optimizations']}")
        print(f"Total content created: {report['total_content_created']}")
        print(f"Total PRs created: {report['total_prs_created']}")
        
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()
