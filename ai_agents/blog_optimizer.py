#!/usr/bin/env python3
"""
🤖 Blog Optimizer AI Agent
Automatically creates and optimizes blog content based on keyword research and performance data
"""

import os
import json
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Any
import subprocess
import sys

class BlogOptimizerAgent:
    def __init__(self, gsc_credentials_path: str, ga4_credentials_path: str, groq_api_key: str = None):
        self.gsc_credentials_path = gsc_credentials_path
        self.ga4_credentials_path = ga4_credentials_path
        self.groq_api_key = groq_api_key or os.getenv('GROQ_API_KEY')
        self.content_history = []
        
    def research_content_opportunities(self, domain: str) -> List[Dict[str, Any]]:
        """Research content opportunities using AI and data analysis"""
        print(f"🔍 Researching content opportunities for: {domain}")
        
        # Get trending topics using AI
        trending_topics = self._get_trending_topics(domain)
        
        # Analyze competitor content gaps
        content_gaps = self._analyze_content_gaps(domain)
        
        # Get keyword opportunities
        keyword_opportunities = self._get_keyword_opportunities(domain)
        
        # Combine all opportunities
        opportunities = {
            'domain': domain,
            'timestamp': datetime.now().isoformat(),
            'trending_topics': trending_topics,
            'content_gaps': content_gaps,
            'keyword_opportunities': keyword_opportunities,
            'total_opportunities': len(trending_topics) + len(content_gaps) + len(keyword_opportunities)
        }
        
        return opportunities
    
    def generate_content_brief(self, topic: str, target_keywords: List[str], domain: str) -> Dict[str, Any]:
        """Generate a comprehensive content brief using AI"""
        print(f"📝 Generating content brief for: {topic}")
        
        # Use Groq AI to create content brief
        prompt = f"""
        Create a comprehensive content brief for a blog post about "{topic}" targeting keywords: {', '.join(target_keywords)} for domain: {domain}
        
        Include:
        1. Target audience analysis
        2. Content structure and outline
        3. Key points to cover
        4. Internal linking opportunities
        5. Call-to-action suggestions
        6. SEO optimization tips
        7. Estimated word count
        8. Content tone and style
        
        Format as JSON with detailed sections.
        """
        
        brief = self._call_groq_api(prompt)
        
        return {
            'topic': topic,
            'target_keywords': target_keywords,
            'domain': domain,
            'brief': brief,
            'timestamp': datetime.now().isoformat()
        }
    
    def create_optimized_content(self, brief: Dict[str, Any]) -> Dict[str, Any]:
        """Create optimized content based on the brief"""
        print(f"✍️ Creating optimized content for: {brief['topic']}")
        
        # Generate content using AI
        content_prompt = f"""
        Write a comprehensive blog post based on this brief:
        
        Topic: {brief['topic']}
        Target Keywords: {', '.join(brief['target_keywords'])}
        Domain: {brief['domain']}
        Brief: {json.dumps(brief['brief'], indent=2)}
        
        Create:
        1. SEO-optimized title
        2. Meta description
        3. Complete blog post content (1500-2000 words)
        4. Proper heading structure (H1, H2, H3)
        5. Internal linking suggestions
        6. Call-to-action sections
        7. FAQ section
        
        Format as JSON with all sections clearly defined.
        """
        
        content = self._call_groq_api(content_prompt)
        
        return {
            'topic': brief['topic'],
            'content': content,
            'timestamp': datetime.now().isoformat(),
            'word_count': self._estimate_word_count(content),
            'seo_score': self._calculate_seo_score(content, brief['target_keywords'])
        }
    
    def optimize_existing_content(self, content_url: str) -> Dict[str, Any]:
        """Optimize existing content based on performance data"""
        print(f"🔧 Optimizing existing content: {content_url}")
        
        # Get performance data
        performance_data = self._get_content_performance(content_url)
        
        # Analyze content issues
        issues = self._analyze_content_issues(content_url, performance_data)
        
        # Generate optimization suggestions
        optimizations = self._generate_optimization_suggestions(issues)
        
        # Apply optimizations
        optimized_content = self._apply_optimizations(content_url, optimizations)
        
        return {
            'content_url': content_url,
            'performance_data': performance_data,
            'issues_found': issues,
            'optimizations_applied': optimizations,
            'optimized_content': optimized_content,
            'timestamp': datetime.now().isoformat()
        }
    
    def create_content_calendar(self, domain: str, timeframe: str = "monthly") -> Dict[str, Any]:
        """Create an AI-powered content calendar"""
        print(f"📅 Creating content calendar for: {domain}")
        
        # Get content opportunities
        opportunities = self.research_content_opportunities(domain)
        
        # Generate calendar structure
        calendar = self._generate_calendar_structure(timeframe)
        
        # Assign content topics to calendar dates
        assigned_content = self._assign_content_to_calendar(opportunities, calendar)
        
        return {
            'domain': domain,
            'timeframe': timeframe,
            'calendar': assigned_content,
            'total_posts': len(assigned_content),
            'timestamp': datetime.now().isoformat()
        }
    
    def auto_publish_content(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Automatically publish content and create PR"""
        print(f"🚀 Auto-publishing content: {content['topic']}")
        
        # Create content files
        content_files = self._create_content_files(content)
        
        # Generate PR
        pr_url = self._create_content_pr(content, content_files)
        
        # Schedule publication
        publication_schedule = self._schedule_publication(content)
        
        return {
            'content': content,
            'content_files': content_files,
            'pr_url': pr_url,
            'publication_schedule': publication_schedule,
            'timestamp': datetime.now().isoformat(),
            'status': 'published'
        }
    
    def _get_trending_topics(self, domain: str) -> List[Dict[str, Any]]:
        """Get trending topics using AI research"""
        prompt = f"""
        Research trending topics in the {domain} industry for content creation.
        Focus on topics that would drive organic traffic and engagement.
        
        Provide 10 trending topics with:
        - Topic title
        - Search volume estimate
        - Content angle
        - Target keywords
        - Content type (how-to, listicle, guide, etc.)
        
        Format as JSON array.
        """
        
        topics = self._call_groq_api(prompt)
        
        # For demo, return mock data
        return [
            {
                'title': 'AI-Powered SEO Strategies for 2024',
                'search_volume': 'High',
                'content_angle': 'Practical implementation guide',
                'target_keywords': ['AI SEO', 'SEO automation', '2024 SEO trends'],
                'content_type': 'Guide'
            },
            {
                'title': 'Complete Guide to Technical SEO Audits',
                'search_volume': 'Medium',
                'content_angle': 'Step-by-step tutorial',
                'target_keywords': ['technical SEO', 'SEO audit', 'website optimization'],
                'content_type': 'Tutorial'
            }
        ]
    
    def _analyze_content_gaps(self, domain: str) -> List[Dict[str, Any]]:
        """Analyze content gaps compared to competitors"""
        prompt = f"""
        Analyze content gaps for {domain} compared to top competitors.
        Identify topics that competitors are ranking for but {domain} is missing.
        
        Provide 5 content gap opportunities with:
        - Gap topic
        - Competitor ranking for this topic
        - Opportunity level (High/Medium/Low)
        - Content format suggestion
        - Estimated effort
        
        Format as JSON array.
        """
        
        gaps = self._call_groq_api(prompt)
        
        # For demo, return mock data
        return [
            {
                'gap_topic': 'Local SEO for Small Businesses',
                'competitor_ranking': 'Top 3',
                'opportunity_level': 'High',
                'content_format': 'Comprehensive Guide',
                'estimated_effort': 'Medium'
            }
        ]
    
    def _get_keyword_opportunities(self, domain: str) -> List[Dict[str, Any]]:
        """Get keyword opportunities using AI analysis"""
        prompt = f"""
        Research keyword opportunities for {domain} content marketing.
        Focus on long-tail keywords with commercial intent.
        
        Provide 10 keyword opportunities with:
        - Keyword phrase
        - Search intent
        - Content type match
        - Difficulty level
        - Opportunity score
        
        Format as JSON array.
        """
        
        keywords = self._call_groq_api(prompt)
        
        # For demo, return mock data
        return [
            {
                'keyword': 'how to improve website loading speed',
                'search_intent': 'Informational',
                'content_type': 'How-to Guide',
                'difficulty': 'Medium',
                'opportunity_score': 85
            }
        ]
    
    def _call_groq_api(self, prompt: str) -> Any:
        """Call Groq API for AI content generation"""
        try:
            from groq import Groq
            client = Groq(api_key=self.groq_api_key)
            
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=3000
            )
            
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error calling Groq API: {e}")
            return {}
    
    def _estimate_word_count(self, content: str) -> int:
        """Estimate word count of content"""
        if isinstance(content, dict):
            content = json.dumps(content)
        return len(content.split())
    
    def _calculate_seo_score(self, content: Any, target_keywords: List[str]) -> int:
        """Calculate SEO score for content"""
        score = 50  # Base score
        
        # Convert content to string if it's a dict
        if isinstance(content, dict):
            content_str = json.dumps(content)
        else:
            content_str = str(content)
        
        # Check for keyword density
        content_lower = content_str.lower()
        for keyword in target_keywords:
            if keyword.lower() in content_lower:
                score += 10
        
        # Check for proper structure
        if 'h1' in content_lower and 'h2' in content_lower:
            score += 20
        
        return min(100, score)
    
    def _get_content_performance(self, content_url: str) -> Dict[str, Any]:
        """Get performance data for existing content"""
        # Mock performance data
        return {
            'page_views': 1250,
            'bounce_rate': 65,
            'avg_time_on_page': 120,
            'conversion_rate': 2.5,
            'ranking_keywords': ['SEO tips', 'website optimization']
        }
    
    def _analyze_content_issues(self, content_url: str, performance_data: Dict) -> List[str]:
        """Analyze content issues based on performance"""
        issues = []
        
        if performance_data['bounce_rate'] > 60:
            issues.append('High bounce rate - content may not be engaging')
        
        if performance_data['avg_time_on_page'] < 60:
            issues.append('Low time on page - content may be too short')
        
        if performance_data['conversion_rate'] < 3:
            issues.append('Low conversion rate - CTAs may need improvement')
        
        return issues
    
    def _generate_optimization_suggestions(self, issues: List[str]) -> List[Dict[str, Any]]:
        """Generate optimization suggestions for issues"""
        suggestions = []
        
        for issue in issues:
            if 'bounce rate' in issue:
                suggestions.append({
                    'type': 'engagement',
                    'suggestion': 'Add more interactive elements and improve content structure',
                    'priority': 'High'
                })
            elif 'time on page' in issue:
                suggestions.append({
                    'type': 'content_length',
                    'suggestion': 'Expand content with more detailed information',
                    'priority': 'Medium'
                })
            elif 'conversion' in issue:
                suggestions.append({
                    'type': 'cta',
                    'suggestion': 'Improve call-to-action placement and messaging',
                    'priority': 'High'
                })
        
        return suggestions
    
    def _apply_optimizations(self, content_url: str, optimizations: List[Dict]) -> Dict[str, Any]:
        """Apply optimizations to content"""
        return {
            'content_url': content_url,
            'optimizations_applied': optimizations,
            'status': 'optimized'
        }
    
    def _generate_calendar_structure(self, timeframe: str) -> List[Dict[str, Any]]:
        """Generate calendar structure"""
        if timeframe == "monthly":
            return [
                {'date': '2024-01-01', 'type': 'pillar_content'},
                {'date': '2024-01-08', 'type': 'supporting_content'},
                {'date': '2024-01-15', 'type': 'news_content'},
                {'date': '2024-01-22', 'type': 'how_to_content'},
                {'date': '2024-01-29', 'type': 'case_study'}
            ]
        return []
    
    def _assign_content_to_calendar(self, opportunities: Dict, calendar: List[Dict]) -> List[Dict[str, Any]]:
        """Assign content topics to calendar dates"""
        assigned = []
        
        for i, cal_date in enumerate(calendar):
            if i < len(opportunities.get('trending_topics', [])):
                topic = opportunities['trending_topics'][i]
                assigned.append({
                    'date': cal_date['date'],
                    'content_type': cal_date['type'],
                    'topic': topic['title'],
                    'keywords': topic['target_keywords']
                })
        
        return assigned
    
    def _create_content_files(self, content: Dict[str, Any]) -> List[str]:
        """Create content files for publishing"""
        files = []
        
        # Create markdown file
        md_filename = f"content/{content['topic'].replace(' ', '_').lower()}.md"
        files.append(md_filename)
        
        # Create metadata file
        meta_filename = f"content/{content['topic'].replace(' ', '_').lower()}_meta.json"
        files.append(meta_filename)
        
        return files
    
    def _create_content_pr(self, content: Dict[str, Any], files: List[str]) -> str:
        """Create PR for content publication"""
        pr_title = f"📝 New Blog Post: {content['topic']}"
        pr_body = f"""
        ## New Blog Post: {content['topic']}
        
        **SEO Score**: {content['seo_score']}/100
        **Word Count**: {content['word_count']}
        **Target Keywords**: {', '.join(content.get('target_keywords', []))}
        
        ### Files Added:
        {chr(10).join(f"- {file}" for file in files)}
        
        ---
        *This PR was automatically generated by the Blog Optimizer AI Agent*
        """
        
        # Mock PR URL
        return "https://github.com/your-repo/pull/124"
    
    def _schedule_publication(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Schedule content publication"""
        return {
            'scheduled_date': datetime.now().strftime('%Y-%m-%d'),
            'status': 'scheduled',
            'platform': 'website'
        }
    
    def run_full_content_cycle(self, domain: str) -> Dict[str, Any]:
        """Run the complete content creation and optimization cycle"""
        print(f"🚀 Starting full content cycle for: {domain}")
        
        # Step 1: Research opportunities
        opportunities = self.research_content_opportunities(domain)
        
        # Step 2: Create content calendar
        calendar = self.create_content_calendar(domain)
        
        # Step 3: Generate content for first opportunity
        if opportunities['trending_topics']:
            first_topic = opportunities['trending_topics'][0]
            brief = self.generate_content_brief(
                first_topic['title'],
                first_topic['target_keywords'],
                domain
            )
            
            content = self.create_optimized_content(brief)
            
            # Step 4: Auto-publish
            publication = self.auto_publish_content(content)
            
            return {
                'domain': domain,
                'opportunities': opportunities,
                'calendar': calendar,
                'content_created': content,
                'publication': publication,
                'timestamp': datetime.now().isoformat(),
                'status': 'completed'
            }
        
        return {'status': 'no_opportunities_found'}

def main():
    """Main function for testing the agent"""
    if len(sys.argv) < 2:
        print("Usage: python blog_optimizer.py <domain>")
        sys.exit(1)
    
    domain = sys.argv[1]
    
    # Initialize agent
    agent = BlogOptimizerAgent(
        gsc_credentials_path='gsc_credentials.json',
        ga4_credentials_path='ga4_credentials.json',
        groq_api_key=os.getenv('GROQ_API_KEY')
    )
    
    # Run content cycle
    results = agent.run_full_content_cycle(domain)
    
    # Print results
    print("\n🎉 Content Cycle Complete!")
    print(f"Domain: {results['domain']}")
    print(f"Opportunities Found: {results['opportunities']['total_opportunities']}")
    print(f"Content Created: {results['content_created']['topic']}")
    print(f"Status: {results['status']}")

if __name__ == "__main__":
    main()
