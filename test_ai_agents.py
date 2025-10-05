#!/usr/bin/env python3
"""
Test script for AI Agents with proper configuration
"""

import os
import sys
import json

def test_ai_agents():
    """Test AI agents with proper configuration"""
    
    print("🧪 Testing AI Agent System...")
    
    # Check if Groq API key is set
    groq_key = os.getenv('GROQ_API_KEY')
    if not groq_key or groq_key.startswith('gsk_1234567890'):
        print("❌ Groq API key not configured properly")
        print("🔑 Please set your real Groq API key:")
        print("   1. Get API key from: https://console.groq.com/keys")
        print("   2. Set environment variable: export GROQ_API_KEY='gsk_your_key'")
        print("   3. Or update ai_agents/ai_agents_config.json")
        return False
    
    print(f"✅ Groq API key configured: {groq_key[:10]}...")
    
    # Test Landing Page Optimizer
    print("\n🔧 Testing Landing Page Optimizer...")
    try:
        from ai_agents.landing_page_optimizer import LandingPageOptimizerAgent
        
        agent = LandingPageOptimizerAgent(
            gsc_credentials_path='gsc_credentials.json',
            ga4_credentials_path='ga4_credentials.json',
            groq_api_key=groq_key
        )
        
        # Test with a simple page
        result = agent.run_full_optimization_cycle("https://example.com")
        print(f"✅ Landing Page Optimizer: Score {result['analysis']['optimization_score']}")
        
    except Exception as e:
        print(f"❌ Landing Page Optimizer error: {e}")
        return False
    
    # Test Blog Optimizer
    print("\n📝 Testing Blog Optimizer...")
    try:
        from ai_agents.blog_optimizer import BlogOptimizerAgent
        
        agent = BlogOptimizerAgent(
            gsc_credentials_path='gsc_credentials.json',
            ga4_credentials_path='ga4_credentials.json',
            groq_api_key=groq_key
        )
        
        # Test content research
        opportunities = agent.research_content_opportunities("example.com")
        print(f"✅ Blog Optimizer: Found {len(opportunities.get('trending_topics', []))} opportunities")
        
    except Exception as e:
        print(f"❌ Blog Optimizer error: {e}")
        return False
    
    # Test Orchestrator
    print("\n🎯 Testing AI Agent Orchestrator...")
    try:
        from ai_agents.ai_agent_orchestrator import AIAgentOrchestrator
        
        orchestrator = AIAgentOrchestrator()
        status = orchestrator.get_workflow_status()
        print(f"✅ Orchestrator: {status['agents_initialized']} agents initialized")
        
    except Exception as e:
        print(f"❌ Orchestrator error: {e}")
        return False
    
    print("\n🎉 All AI Agents are working correctly!")
    return True

def setup_environment():
    """Setup environment for testing"""
    print("🔧 Setting up environment...")
    
    # Load configuration
    config_path = 'ai_agents/ai_agents_config.json'
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # Set environment variables
        if config.get('groq_api_key'):
            os.environ['GROQ_API_KEY'] = config['groq_api_key']
            print(f"✅ Loaded Groq API key from config")
    
    print("✅ Environment setup complete")

if __name__ == "__main__":
    setup_environment()
    success = test_ai_agents()
    
    if success:
        print("\n🚀 Your AI Agent system is ready!")
        print("📋 Next steps:")
        print("   1. Run workflows: python ai_agents/ai_agent_orchestrator.py run landing_pages")
        print("   2. Enable scheduling: python ai_agents/ai_agent_orchestrator.py schedule")
        print("   3. Monitor dashboard: http://localhost:5000")
    else:
        print("\n❌ Please fix the errors above before proceeding")
        sys.exit(1)

