#!/usr/bin/env python3
"""
Advanced GSC SEO Analyzer
=========================
This tool provides comprehensive SEO analysis with two modes:
1. Page Analysis: Analyze performance for a specific page
2. Cannibalization Check: Find all pages ranking for a specific keyword

Usage:
    # Page analysis mode (default 90 vs 7 days)
    python scripts/advanced_gsc_analyzer.py --page "/fr/features/ai-summarizer"
    
    # Page analysis mode (custom 7 vs 1 days)
    python scripts/advanced_gsc_analyzer.py --page "/pt/features/video-downloader" --long-days 7 --short-days 1
    
    # Cannibalization checking mode
    python scripts/advanced_gsc_analyzer.py --query "best chat gpt prompts"
"""

import argparse
import os
import sys
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple

try:
    from googleapiclient.discovery import build
    from google.oauth2 import service_account
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Error: Required packages not installed.")
    print("Please run: pip install google-api-python-client google-auth-oauthlib google-auth-httplib2 requests beautifulsoup4")
    sys.exit(1)


def find_credentials_file(default_path: str) -> str:
    """
    Smart credential file detection.
    Checks multiple paths to handle running from different directories.
    """
    paths_to_check = [
        default_path,
        'gsc_credentials.json',
        'scripts/gsc_credentials.json',
    ]
    
    for path in paths_to_check:
        if os.path.exists(path):
            return path
    
    print("❌ Credentials file not found. Checked the following paths:")
    for path in paths_to_check:
        print(f"   - {path}")
    print("\nMake sure gsc_credentials.json exists in either:")
    print("   - Current directory (if running from scripts/)")
    print("   - scripts/ directory (if running from project root)")
    print("   - Or specify custom path with --credentials parameter")
    sys.exit(1)


class AdvancedGSCAnalyzer:
    """Advanced GSC query and SEO analysis tool."""
    
    def __init__(self, credentials_path: str):
        self.credentials_path = credentials_path
        self.service = None

    def authenticate(self):
        """Authenticate with GSC API."""
        try:
            scopes = ['https://www.googleapis.com/auth/webmasters.readonly']
            credentials = service_account.Credentials.from_service_account_file(
                self.credentials_path, scopes=scopes
            )
            self.service = build('searchconsole', 'v1', credentials=credentials, cache_discovery=False)
            print("✅ Connected to Google Search Console")
        except Exception as e:
            print(f"❌ Authentication failed: {e}")
            sys.exit(1)

    def get_sites(self) -> List[str]:
        """Get available sites."""
        if not self.service:
            return []
        sites = self.service.sites().list().execute()
        return [site['siteUrl'] for site in sites.get('siteEntry', [])]

    def query_gsc_data(self, site: str, start_date: str, end_date: str, page_filter: str, limit: int = 250) -> List[Dict]:
        """Query GSC data for a specific date range."""
        request_body = {
            'startDate': start_date,
            'endDate': end_date,
            'dimensions': ['query'],
            'dimensionFilterGroups': [{'filters': [{'dimension': 'page', 'operator': 'contains', 'expression': page_filter}]}],
            'rowLimit': limit
        }
        try:
            if not self.service:
                return []
            response = self.service.searchanalytics().query(siteUrl=site, body=request_body).execute()
            return response.get('rows', [])
        except Exception as e:
            print(f"❌ GSC query failed: {e}")
            return []

    def query_pages_for_keyword(self, site: str, start_date: str, end_date: str, keyword: str, limit: int = 250) -> List[Dict]:
        """Query GSC data to find all pages ranking for a specific keyword."""
        request_body = {
            'startDate': start_date,
            'endDate': end_date,
            'dimensions': ['page'],
            'dimensionFilterGroups': [{'filters': [{'dimension': 'query', 'operator': 'contains', 'expression': keyword}]}],
            'rowLimit': limit
        }
        try:
            if not self.service:
                return []
            response = self.service.searchanalytics().query(siteUrl=site, body=request_body).execute()
            return response.get('rows', [])
        except Exception as e:
            print(f"❌ GSC query failed: {e}")
            return []

    def analyze_momentum(self, data_long: List[Dict], data_short: List[Dict]) -> Tuple[List[Dict], List[Dict]]:
        """Identify rising and fading keywords based on position changes."""
        query_data_long = {row['keys'][0]: row for row in data_long}
        query_data_short = {row['keys'][0]: row for row in data_short}

        rising_stars = []
        fading_giants = []

        for query, data_short_row in query_data_short.items():
            if query in query_data_long:
                data_long_row = query_data_long[query]
                
                pos_short = data_short_row['position']
                pos_long = data_long_row['position']
                position_change = pos_long - pos_short
                
                clicks_short = data_short_row.get('clicks', 0)
                impressions_short = data_short_row.get('impressions', 0)
                clicks_long = data_long_row.get('clicks', 0)
                impressions_long = data_long_row.get('impressions', 0)
                
                volume_score = (impressions_short * 2 + impressions_long) / 3 + (clicks_short * 10 + clicks_long * 5)
                
                if volume_score >= 10 and abs(position_change) > 2:
                    keyword_data = {
                        'query': query,
                        'pos_long': pos_long,
                        'pos_short': pos_short,
                        'change': position_change,
                        'clicks_short': clicks_short,
                        'clicks_long': clicks_long,
                        'impressions_short': impressions_short,
                        'impressions_long': impressions_long,
                        'volume_score': volume_score
                    }
                    
                    if position_change > 2:
                        rising_stars.append(keyword_data)
                    elif position_change < -2:
                        fading_giants.append(keyword_data)
        
        rising_stars.sort(key=lambda x: x['change'] * x['volume_score'], reverse=True)
        fading_giants.sort(key=lambda x: abs(x['change']) * x['volume_score'], reverse=True)
        
        return rising_stars, fading_giants

    def find_striking_distance(self, data_long: List[Dict]) -> List[Dict]:
        """Find keywords with high impressions in positions 11-20."""
        opportunities = [
            row for row in data_long 
            if 11 <= row['position'] <= 20 and row['impressions'] > 50
        ]
        opportunities.sort(key=lambda x: x['impressions'], reverse=True)
        return opportunities

    def analyze_serp(self, query: str) -> Tuple[List[str], List[str]]:
        """Scrape Google SERP for features and 'People Also Ask' questions."""
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        try:
            response = requests.get(f"https://www.google.com/search?q={query.replace(' ', '+')}&hl=en", headers=headers)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"❌ SERP analysis failed: {e}")
            return [], []

        soup = BeautifulSoup(response.text, 'html.parser')
        features = []
        paa_questions = []

        if soup.find("div", {"class": "O3Q5dd"}): features.append("Video Carousel")
        if soup.find("div", {"class": "related-question-pair"}): features.append("People Also Ask")
        if soup.find("div", {"class": "ULSxyf"}): features.append("Image Pack")
        if soup.find("g-scrolling-carousel"): features.append("Top Stories/Carousel")
        
        paa_divs = soup.find_all("div", {"class": "related-question-pair"})
        for div in paa_divs:
            question = div.find("div", role="heading")
            if question:
                paa_questions.append(question.get_text(strip=True))
                
        return features, paa_questions

    def print_analysis(self, page_filter: str, top_keyword: str, momentum: Tuple, striking_distance: List, serp: Tuple, top_keywords: List, long_days: int, short_days: int):
        rising, fading = momentum
        serp_features, paa = serp

        print(f"\n\n📊 Full SEO Analysis for page: {page_filter}")
        print("=" * 120)

        print(f"\n📈 Momentum Analysis ({long_days} days vs {short_days} days)")
        print("-" * 120)
        print("🚀 Rising Stars (Position improved >2, volume-weighted)")
        print(f"{'Keyword':<45} {'Long Pos':<10} {'Short Pos':<10} {'Change':<8} {'Long Clicks':<12} {'Short Clicks':<12} {'Long Impr':<12} {'Short Impr':<12}")
        print("-" * 120)
        for r in rising[:8]:
            print(f"{r['query']:<45} {r['pos_long']:<10.1f} {r['pos_short']:<10.1f} {r['change']:<+8.1f} {r['clicks_long']:<12} {r['clicks_short']:<12} {r['impressions_long']:<12} {r['impressions_short']:<12}")
        
        print(f"\n📉 Fading Giants (Position dropped >2, volume-weighted)")
        print(f"{'Keyword':<45} {'Long Pos':<10} {'Short Pos':<10} {'Change':<8} {'Long Clicks':<12} {'Short Clicks':<12} {'Long Impr':<12} {'Short Impr':<12}")
        print("-" * 120)
        for f in fading[:8]:
            print(f"{f['query']:<45} {f['pos_long']:<10.1f} {f['pos_short']:<10.1f} {f['change']:<+8.1f} {f['clicks_long']:<12} {f['clicks_short']:<12} {f['impressions_long']:<12} {f['impressions_short']:<12}")

        print(f"\n\n🎯 Striking Distance Opportunities (Positions 11-20, >50 impressions in last {long_days} days)")
        print("-" * 120)
        print(f"{'Keyword':<50} {'Position':<12} {'Clicks':<8} {'Impressions':<12}")
        print("-" * 120)
        for s in striking_distance[:8]:
            print(f"{s['keys'][0]:<50} {s['position']:<12.1f} {s.get('clicks', 0):<8} {s['impressions']:<12}")
        
        print(f"\n\n🔍 SERP Analysis for top keyword: '{top_keyword}'")
        print("-" * 120)
        if serp_features:
            print("Detected SERP Features:", ", ".join(serp_features))
        else:
            print("No special SERP features detected.")
        
        if paa:
            print("\nPeople Also Ask Questions:")
            for q in paa: print(f"  - {q}")

        print(f"\n\n📋 Top 15 Keywords (Last {long_days} days by clicks)")
        print("-" * 120)
        print(f"{'Keyword':<50} {'Clicks':<8} {'Impressions':<12} {'CTR%':<8} {'Position':<10}")
        print("-" * 120)
        for k in top_keywords[:15]:
            ctr = (k.get('clicks', 0) / k.get('impressions', 1)) * 100 if k.get('impressions', 0) > 0 else 0
            print(f"{k['keys'][0]:<50} {k.get('clicks', 0):<8} {k.get('impressions', 0):<12} {ctr:<8.1f} {k.get('position', 0):<10.1f}")

    def print_cannibalization_analysis(self, keyword: str, pages_data: List[Dict]):
        """Print cannibalization analysis for a specific keyword."""
        print(f"\n\n🔍 Cannibalization Analysis for keyword: '{keyword}'")
        print("=" * 120)
        
        if not pages_data:
            print("✅ No pages found ranking for this keyword. Safe to create new content.")
            return
        
        pages_sorted = sorted(pages_data, key=lambda x: x.get('clicks', 0), reverse=True)
        
        print(f"⚠️  Found {len(pages_sorted)} pages ranking for this keyword:")
        print("-" * 120)
        print(f"{'Page URL':<60} {'Clicks':<8} {'Impressions':<12} {'CTR%':<8} {'Position':<10}")
        print("-" * 120)
        
        for page in pages_sorted[:10]:
            url = page['keys'][0]
            clicks = page.get('clicks', 0)
            impressions = page.get('impressions', 0)
            ctr = (clicks / impressions) * 100 if impressions > 0 else 0
            position = page.get('position', 0)
            
            print(f"{url:<60} {clicks:<8} {impressions:<12} {ctr:<8.1f} {position:<10.1f}")
        
        print("\n📋 Cannibalization Analysis:")
        high_performing = [p for p in pages_sorted if p.get('clicks', 0) > 10 or p.get('impressions', 0) > 100]
        
        if high_performing:
            print(f"❌ STOP: {len(high_performing)} high-performing pages found.")
            print("   Recommendation: Optimize existing content instead of creating new.")
            print("   Top performing pages:")
            for page in high_performing[:3]:
                print(f"   - {page['keys'][0]} ({page.get('clicks', 0)} clicks, {page.get('impressions', 0)} impressions)")
        else:
            print("⚠️  Low-performing pages found. Consider:")
            print("   - Optimizing existing pages first")
            print("   - Or creating new content and redirecting old URLs")
            print("   - Consolidating similar content")

def main():
    parser = argparse.ArgumentParser(description='Advanced GSC SEO Analyzer')
    parser.add_argument('--credentials', default='scripts/gsc_credentials.json', help='Credentials file (auto-detects if not specified)')
    parser.add_argument('--site', help='Site URL (optional - will use first available)')
    parser.add_argument('--long-days', type=int, default=90, help='Number of days for the long-term period (default: 90)')
    parser.add_argument('--short-days', type=int, default=7, help='Number of days for the short-term period (default: 7)')
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--page', help='Page filter for analysis (e.g., "/fr/features/audio-summarizer")')
    group.add_argument('--query', help='Query for cannibalization checking (e.g., "best chat gpt prompts")')
    
    args = parser.parse_args()
    
    credentials_path = find_credentials_file(args.credentials)
    analyzer = AdvancedGSCAnalyzer(credentials_path)
    analyzer.authenticate()

    site = args.site
    if not site:
        sites = analyzer.get_sites()
        if not sites:
            print("❌ No sites available")
            return
        site = sites[0]
        print(f"🌐 Using site: {site}")

    end_date = datetime.now() - timedelta(days=3)
    start_date_long = (end_date - timedelta(days=args.long_days)).strftime('%Y-%m-%d')
    start_date_short = (end_date - timedelta(days=args.short_days)).strftime('%Y-%m-%d')
    end_date_str = end_date.strftime('%Y-%m-%d')

    if args.query:
        print(f"🔍 Checking for cannibalization of keyword: '{args.query}'...")
        pages_data = analyzer.query_pages_for_keyword(site, start_date_long, end_date_str, args.query)
        analyzer.print_cannibalization_analysis(args.query, pages_data)
    else:
        print(f"🔍 Analyzing page: {args.page}...")
        data_long = analyzer.query_gsc_data(site, start_date_long, end_date_str, args.page)
        data_short = analyzer.query_gsc_data(site, start_date_short, end_date_str, args.page)

        if not data_long:
            print(f"❌ No data found for the last {args.long_days} days. Cannot perform analysis.")
            return

        top_keywords_long = sorted(data_long, key=lambda x: x['clicks'], reverse=True)
        top_keyword = top_keywords_long[0]['keys'][0] if top_keywords_long else ""

        momentum = analyzer.analyze_momentum(data_long, data_short)
        striking_distance = analyzer.find_striking_distance(data_long)
        serp = analyzer.analyze_serp(top_keyword)

        analyzer.print_analysis(args.page, top_keyword, momentum, striking_distance, serp, top_keywords_long, args.long_days, args.short_days)

if __name__ == '__main__':
    main()
 