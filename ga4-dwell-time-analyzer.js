import { BetaAnalyticsDataClient } from '@google-analytics/data';
import * as fs from 'fs';
import * as path from 'path';
import { fileURLToPath } from 'url';
import dotenv from 'dotenv';

// Load environment variables
dotenv.config();
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
class GA4DwellTimeAnalyzer {
    constructor(credentialsPath, propertyId) {
        // Load credentials from file
        const credentials = JSON.parse(fs.readFileSync(credentialsPath, 'utf8'));
        this.analyticsDataClient = new BetaAnalyticsDataClient({
            credentials: credentials
        });
        this.propertyId = propertyId;
    }
    async analyzeDwellTime(startDate = '7daysAgo', endDate = 'today', limit = 100) {
        try {
            console.log(`🔍 Analyzing dwell time and scroll depth for ${this.propertyId} from ${startDate} to ${endDate}`);
            const [response] = await this.analyticsDataClient.runReport({
                property: `properties/${this.propertyId}`,
                dateRanges: [
                    {
                        startDate,
                        endDate,
                    },
                ],
                dimensions: [
                    {
                        name: 'landingPage',
                    },
                ],
                metrics: [
                    {
                        name: 'sessions',
                    },
                    {
                        name: 'averageSessionDuration',
                    },
                    {
                        name: 'bounceRate',
                    },
                    {
                        name: 'engagedSessions',
                    },
                    {
                        name: 'screenPageViews',
                    },
                    {
                        name: 'scrolledUsers',
                    },
                    {
                        name: 'userEngagementDuration',
                    },
                ],
                limit: limit,
                orderBys: [
                    {
                        metric: {
                            metricName: 'sessions',
                        },
                        desc: true,
                    },
                ],
            });
            if (!response.rows || response.rows.length === 0) {
                throw new Error('No data found for the specified date range');
            }
            const dwellTimeData = response.rows.map((row) => {
                const landingPage = row.dimensionValues?.[0]?.value || '';
                const sessions = parseInt(row.metricValues?.[0]?.value || '0');
                const averageSessionDuration = parseFloat(row.metricValues?.[1]?.value || '0');
                const bounceRate = parseFloat(row.metricValues?.[2]?.value || '0');
                const engagedSessions = parseInt(row.metricValues?.[3]?.value || '0');
                const pageViews = parseInt(row.metricValues?.[4]?.value || '0');
                const scrolledUsers = parseInt(row.metricValues?.[5]?.value || '0');
                const userEngagementDuration = parseFloat(row.metricValues?.[6]?.value || '0');
                const engagementRate = sessions > 0 ? (engagedSessions / sessions) * 100 : 0;
                const pagesPerSession = sessions > 0 ? pageViews / sessions : 0;
                
                // Calculate scroll depth metrics
                const scrollRate = sessions > 0 ? (scrolledUsers / sessions) * 100 : 0;
                const avgEngagementDuration = sessions > 0 ? userEngagementDuration / sessions : 0;
                
                // Calculate a comprehensive dwell time score including scroll depth
                const dwellTimeScore = this.calculateDwellTimeScore(
                    averageSessionDuration, 
                    bounceRate, 
                    engagementRate, 
                    pagesPerSession,
                    scrollRate,
                    avgEngagementDuration
                );
                return {
                    landingPage,
                    sessions,
                    averageSessionDuration,
                    bounceRate,
                    engagedSessions,
                    engagementRate,
                    dwellTimeScore,
                    pagesPerSession,
                    scrolledUsers,
                    scrollRate,
                    userEngagementDuration,
                    avgEngagementDuration,
                };
            });
            // Filter out pages with very low sessions (noise)
            const filteredData = dwellTimeData.filter(page => page.sessions >= 5);
            return this.generateAnalysis(filteredData);
        }
        catch (error) {
            console.error('Error analyzing dwell time:', error);
            throw error;
        }
    }
    calculateDwellTimeScore(avgSessionDuration, bounceRate, engagementRate, pagesPerSession, scrollRate, avgEngagementDuration) {
        // Normalize values to 0-100 scale and weight them
        const sessionDurationScore = Math.min(avgSessionDuration / 300 * 100, 100); // 5 minutes = 100
        const bounceRateScore = Math.max(0, 100 - bounceRate); // Lower bounce rate = higher score
        const engagementScore = engagementRate; // Already in percentage
        const pagesPerSessionScore = Math.min(pagesPerSession / 5 * 100, 100); // 5 pages = 100
        const scrollDepthScore = Math.min(scrollRate, 100); // Scroll rate as percentage
        const engagementDurationScore = Math.min(avgEngagementDuration / 180 * 100, 100); // 3 minutes = 100
        
        // Updated weighted average including scroll depth and engagement duration
        return (sessionDurationScore * 0.25 +
            bounceRateScore * 0.15 +
            engagementScore * 0.25 +
            pagesPerSessionScore * 0.05 +
            scrollDepthScore * 0.20 +
            engagementDurationScore * 0.10);
    }
    generateAnalysis(data) {
        if (data.length === 0) {
            throw new Error('No data available for analysis');
        }
        // Sort by dwell time score
        const sortedData = [...data].sort((a, b) => b.dwellTimeScore - a.dwellTimeScore);
        // Get top and bottom performers (show more results)
        const topCount = Math.min(20, Math.ceil(data.length * 0.4));
        const bottomCount = Math.min(20, Math.ceil(data.length * 0.4));
        const topPerformers = sortedData.slice(0, topCount);
        const poorPerformers = sortedData.slice(-bottomCount).reverse();
        // Calculate averages
        const totalSessions = data.reduce((sum, page) => sum + page.sessions, 0);
        const avgSessionDuration = data.reduce((sum, page) => sum + page.averageSessionDuration, 0) / data.length;
        const avgBounceRate = data.reduce((sum, page) => sum + page.bounceRate, 0) / data.length;
        const avgEngagementRate = data.reduce((sum, page) => sum + page.engagementRate, 0) / data.length;
        const avgDwellTimeScore = data.reduce((sum, page) => sum + page.dwellTimeScore, 0) / data.length;
        const avgScrollRate = data.reduce((sum, page) => sum + page.scrollRate, 0) / data.length;
        const avgEngagementDuration = data.reduce((sum, page) => sum + page.avgEngagementDuration, 0) / data.length;
        
        // Performance tiers
        const excellent = sortedData.filter(page => page.dwellTimeScore >= 80);
        const good = sortedData.filter(page => page.dwellTimeScore >= 60 && page.dwellTimeScore < 80);
        const average = sortedData.filter(page => page.dwellTimeScore >= 40 && page.dwellTimeScore < 60);
        const poor = sortedData.filter(page => page.dwellTimeScore < 40);
        
        // Scroll depth analysis
        const highScrollPages = sortedData.filter(page => page.scrollRate >= 50);
        const mediumScrollPages = sortedData.filter(page => page.scrollRate >= 25 && page.scrollRate < 50);
        const lowScrollPages = sortedData.filter(page => page.scrollRate < 25);
        
        // Language analysis
        const englishPages = sortedData.filter(page => !page.landingPage.startsWith('/es/') && !page.landingPage.startsWith('/de/') && !page.landingPage.startsWith('/fr/') && !page.landingPage.startsWith('/it/') && !page.landingPage.startsWith('/pt/') && !page.landingPage.startsWith('/jp/') && !page.landingPage.startsWith('/ko/') && !page.landingPage.startsWith('/nl/') && !page.landingPage.startsWith('/ru/') && !page.landingPage.startsWith('/tr/') && !page.landingPage.startsWith('/id/') && !page.landingPage.startsWith('/zh/'));
        const spanishPages = sortedData.filter(page => page.landingPage.startsWith('/es/'));
        const otherLanguages = sortedData.filter(page => page.landingPage.startsWith('/de/') || page.landingPage.startsWith('/fr/') || page.landingPage.startsWith('/it/') || page.landingPage.startsWith('/pt/') || page.landingPage.startsWith('/jp/') || page.landingPage.startsWith('/ko/') || page.landingPage.startsWith('/nl/') || page.landingPage.startsWith('/ru/') || page.landingPage.startsWith('/tr/') || page.landingPage.startsWith('/id/') || page.landingPage.startsWith('/zh/'));
        
        // Page type analysis
        const featurePages = sortedData.filter(page => page.landingPage.includes('/features/'));
        const blogPages = sortedData.filter(page => page.landingPage.includes('/blog/'));
        const alternativePages = sortedData.filter(page => page.landingPage.includes('/alternatives/'));
        const helpPages = sortedData.filter(page => page.landingPage.includes('/help/'));
        const transcriptionPages = sortedData.filter(page => page.landingPage.includes('/transcription/'));
        
        // Traffic distribution
        const highTraffic = sortedData.filter(page => page.sessions >= 1000);
        const mediumTraffic = sortedData.filter(page => page.sessions >= 100 && page.sessions < 1000);
        const lowTraffic = sortedData.filter(page => page.sessions < 100);
        
        return {
            topPerformers,
            poorPerformers,
            averages: {
                avgSessionDuration,
                avgBounceRate,
                avgEngagementRate,
                avgDwellTimeScore,
                avgScrollRate,
                avgEngagementDuration,
            },
            totalPages: data.length,
            totalSessions,
            performanceTiers: {
                excellent,
                good,
                average,
                poor
            },
            scrollDepthTiers: {
                high: highScrollPages,
                medium: mediumScrollPages,
                low: lowScrollPages
            },
            languageAnalysis: {
                english: englishPages,
                spanish: spanishPages,
                other: otherLanguages
            },
            pageTypes: {
                features: featurePages,
                blog: blogPages,
                alternatives: alternativePages,
                help: helpPages,
                transcription: transcriptionPages
            },
            trafficDistribution: {
                high: highTraffic,
                medium: mediumTraffic,
                low: lowTraffic
            }
        };
    }
    async analyzeSpecificPage(pagePath, startDate = '30daysAgo', endDate = 'today') {
        try {
            console.log(`🔍 Analyzing specific page with scroll depth: ${pagePath} from ${startDate} to ${endDate}`);
            
            // Get data for the specific page
            const [pageResponse] = await this.analyticsDataClient.runReport({
                property: `properties/${this.propertyId}`,
                dateRanges: [
                    {
                        startDate,
                        endDate,
                    },
                ],
                dimensions: [
                    {
                        name: 'landingPage',
                    },
                ],
                metrics: [
                    {
                        name: 'sessions',
                    },
                    {
                        name: 'averageSessionDuration',
                    },
                    {
                        name: 'bounceRate',
                    },
                    {
                        name: 'engagedSessions',
                    },
                    {
                        name: 'screenPageViews',
                    },
                    {
                        name: 'scrolledUsers',
                    },
                    {
                        name: 'userEngagementDuration',
                    },
                ],
                dimensionFilter: {
                    filter: {
                        fieldName: 'landingPage',
                        stringFilter: {
                            matchType: 'EXACT',
                            value: pagePath
                        }
                    }
                }
            });
            
            // Get comparative data (similar pages and site averages)
            const [siteResponse] = await this.analyticsDataClient.runReport({
                property: `properties/${this.propertyId}`,
                dateRanges: [
                    {
                        startDate,
                        endDate,
                    },
                ],
                dimensions: [
                    {
                        name: 'landingPage',
                    },
                ],
                metrics: [
                    {
                        name: 'sessions',
                    },
                    {
                        name: 'averageSessionDuration',
                    },
                    {
                        name: 'bounceRate',
                    },
                    {
                        name: 'engagedSessions',
                    },
                    {
                        name: 'screenPageViews',
                    },
                    {
                        name: 'scrolledUsers',
                    },
                    {
                        name: 'userEngagementDuration',
                    },
                ],
                limit: 200,
                orderBys: [
                    {
                        metric: {
                            metricName: 'sessions',
                        },
                        desc: true,
                    },
                ],
            });
            
            if (!pageResponse.rows || pageResponse.rows.length === 0) {
                throw new Error(`No data found for page: ${pagePath}`);
            }
            
            // Process specific page data
            const pageRow = pageResponse.rows[0];
            const pageData = {
                landingPage: pageRow.dimensionValues?.[0]?.value || '',
                sessions: parseInt(pageRow.metricValues?.[0]?.value || '0'),
                averageSessionDuration: parseFloat(pageRow.metricValues?.[1]?.value || '0'),
                bounceRate: parseFloat(pageRow.metricValues?.[2]?.value || '0'),
                engagedSessions: parseInt(pageRow.metricValues?.[3]?.value || '0'),
                pageViews: parseInt(pageRow.metricValues?.[4]?.value || '0'),
                scrolledUsers: parseInt(pageRow.metricValues?.[5]?.value || '0'),
                userEngagementDuration: parseFloat(pageRow.metricValues?.[6]?.value || '0'),
            };
            
            pageData.engagementRate = pageData.sessions > 0 ? (pageData.engagedSessions / pageData.sessions) * 100 : 0;
            pageData.pagesPerSession = pageData.sessions > 0 ? pageData.pageViews / pageData.sessions : 0;
            pageData.scrollRate = pageData.sessions > 0 ? (pageData.scrolledUsers / pageData.sessions) * 100 : 0;
            pageData.avgEngagementDuration = pageData.sessions > 0 ? pageData.userEngagementDuration / pageData.sessions : 0;
            pageData.dwellTimeScore = this.calculateDwellTimeScore(
                pageData.averageSessionDuration,
                pageData.bounceRate,
                pageData.engagementRate,
                pageData.pagesPerSession,
                pageData.scrollRate,
                pageData.avgEngagementDuration
            );
            
            // Process site-wide data for comparison
            const siteData = siteResponse.rows ? siteResponse.rows.map((row) => {
                const sessions = parseInt(row.metricValues?.[0]?.value || '0');
                const averageSessionDuration = parseFloat(row.metricValues?.[1]?.value || '0');
                const bounceRate = parseFloat(row.metricValues?.[2]?.value || '0');
                const engagedSessions = parseInt(row.metricValues?.[3]?.value || '0');
                const pageViews = parseInt(row.metricValues?.[4]?.value || '0');
                const scrolledUsers = parseInt(row.metricValues?.[5]?.value || '0');
                const userEngagementDuration = parseFloat(row.metricValues?.[6]?.value || '0');
                
                const engagementRate = sessions > 0 ? (engagedSessions / sessions) * 100 : 0;
                const pagesPerSession = sessions > 0 ? pageViews / sessions : 0;
                const scrollRate = sessions > 0 ? (scrolledUsers / sessions) * 100 : 0;
                const avgEngagementDuration = sessions > 0 ? userEngagementDuration / sessions : 0;
                
                return {
                    landingPage: row.dimensionValues?.[0]?.value || '',
                    sessions,
                    averageSessionDuration,
                    bounceRate,
                    engagedSessions,
                    engagementRate,
                    pagesPerSession,
                    scrolledUsers,
                    scrollRate,
                    avgEngagementDuration,
                    dwellTimeScore: this.calculateDwellTimeScore(averageSessionDuration, bounceRate, engagementRate, pagesPerSession, scrollRate, avgEngagementDuration)
                };
            }).filter(page => page.sessions >= 5) : [];
            
            // Find similar pages (same type/category)
            const similarPages = siteData.filter(page => {
                if (page.landingPage === pagePath) return false;
                
                // Check if it's the same type of page
                const pageType = this.getPageType(pagePath);
                const otherPageType = this.getPageType(page.landingPage);
                
                return pageType === otherPageType;
            }).sort((a, b) => b.dwellTimeScore - a.dwellTimeScore).slice(0, 10);
            
            // Calculate site averages
            const siteAverages = {
                avgSessionDuration: siteData.reduce((sum, page) => sum + page.averageSessionDuration, 0) / siteData.length,
                avgBounceRate: siteData.reduce((sum, page) => sum + page.bounceRate, 0) / siteData.length,
                avgEngagementRate: siteData.reduce((sum, page) => sum + page.engagementRate, 0) / siteData.length,
                avgDwellTimeScore: siteData.reduce((sum, page) => sum + page.dwellTimeScore, 0) / siteData.length,
                avgScrollRate: siteData.reduce((sum, page) => sum + page.scrollRate, 0) / siteData.length,
                avgEngagementDuration: siteData.reduce((sum, page) => sum + page.avgEngagementDuration, 0) / siteData.length,
            };
            
            // Calculate ranking
            const sortedPages = siteData.sort((a, b) => b.dwellTimeScore - a.dwellTimeScore);
            const pageRanking = sortedPages.findIndex(page => page.landingPage === pagePath) + 1;
            
            return {
                pageData,
                siteAverages,
                similarPages,
                pageRanking,
                totalPages: siteData.length,
                dateRange: { startDate, endDate }
            };
            
        } catch (error) {
            console.error('Error analyzing specific page:', error);
            throw error;
        }
    }
    
    getPageType(pagePath) {
        if (pagePath.includes('/features/')) return 'feature';
        if (pagePath.includes('/blog/')) return 'blog';
        if (pagePath.includes('/alternatives/')) return 'alternative';
        if (pagePath.includes('/help/')) return 'help';
        if (pagePath.includes('/transcription/')) return 'transcription';
        if (pagePath === '/' || pagePath.includes('/es') || pagePath.includes('/de')) return 'homepage';
        return 'other';
    }
    
    getScrollDepthLevel(scrollRate) {
        if (scrollRate >= 70) return '🟢 Excellent';
        if (scrollRate >= 50) return '🟡 Good';
        if (scrollRate >= 25) return '🟠 Average';
        return '🔴 Poor';
    }
    
    formatSpecificPageResults(results) {
        const { pageData, siteAverages, similarPages, pageRanking, totalPages, dateRange } = results;
        
        const formatDuration = (seconds) => {
            const minutes = Math.floor(seconds / 60);
            const remainingSeconds = Math.floor(seconds % 60);
            return `${minutes}m ${remainingSeconds}s`;
        };
        
        const getPerformanceLevel = (score) => {
            if (score >= 80) return '🟢 Excellent';
            if (score >= 60) return '🟡 Good';
            if (score >= 40) return '🟠 Average';
            return '🔴 Poor';
        };
        
        const getComparison = (pageValue, siteValue, isHigherBetter = true) => {
            const diff = ((pageValue - siteValue) / siteValue) * 100;
            const diffText = Math.abs(diff).toFixed(1);
            
            if (Math.abs(diff) < 5) return `≈ ${diffText}% (similar to site average)`;
            
            if (isHigherBetter) {
                return diff > 0 ? `📈 ${diffText}% above site average` : `📉 ${diffText}% below site average`;
            } else {
                return diff > 0 ? `📉 ${diffText}% above site average` : `📈 ${diffText}% below site average`;
            }
        };
        
        const formatSimilarPage = (page) => {
            return `   • ${page.landingPage} - Score: ${page.dwellTimeScore.toFixed(1)}/100, Sessions: ${page.sessions.toLocaleString()}, Scroll: ${page.scrollRate.toFixed(1)}%`;
        };
        
        const generateRecommendations = (pageData, siteAverages, similarPages) => {
            const recommendations = [];
            
            // Performance-based recommendations
            if (pageData.dwellTimeScore < 40) {
                recommendations.push("🚨 URGENT: This page has a very poor dwell time score. Consider a complete content audit.");
            }
            
            if (pageData.averageSessionDuration < siteAverages.avgSessionDuration) {
                recommendations.push("⏱️ DURATION: Add more engaging content to increase session duration");
            }
            
            if (pageData.bounceRate > siteAverages.avgBounceRate) {
                recommendations.push("🎯 ENGAGEMENT: Improve initial page impression to reduce bounce rate");
            }
            
            if (pageData.pagesPerSession < 2) {
                recommendations.push("🔗 NAVIGATION: Add more internal links to encourage exploration");
            }
            
            // Scroll-specific recommendations
            if (pageData.scrollRate < 25) {
                recommendations.push("📜 SCROLL DEPTH: Very low scroll rate - improve content above-the-fold to encourage scrolling");
            } else if (pageData.scrollRate < 50) {
                recommendations.push("📜 SCROLL DEPTH: Moderate scroll rate - consider adding more engaging content mid-page");
            }
            
            if (pageData.scrollRate < siteAverages.avgScrollRate) {
                recommendations.push("📊 SCROLL BENCHMARK: Below-average scroll rate - analyze content structure and visual hierarchy");
            }
            
            // Engagement duration recommendations
            if (pageData.avgEngagementDuration < siteAverages.avgEngagementDuration) {
                recommendations.push("⏰ ENGAGEMENT TIME: Below-average engagement duration - focus on content quality and interactivity");
            }
            
            // Comparison-based recommendations
            if (similarPages.length > 0) {
                const topSimilar = similarPages[0];
                if (topSimilar.dwellTimeScore > pageData.dwellTimeScore + 10) {
                    recommendations.push(`📊 BENCHMARK: Study ${topSimilar.landingPage} (${topSimilar.dwellTimeScore.toFixed(1)} score, ${topSimilar.scrollRate.toFixed(1)}% scroll) for improvement ideas`);
                }
            }
            
            // Traffic-based recommendations
            if (pageData.sessions > 1000) {
                recommendations.push("📈 HIGH TRAFFIC: This page gets significant traffic - optimizations will have major impact");
            }
            
            if (pageData.sessions < 100) {
                recommendations.push("🔍 LOW TRAFFIC: Consider SEO optimization or promotion to increase visibility");
            }
            
            return recommendations;
        };
        
        const recommendations = generateRecommendations(pageData, siteAverages, similarPages);
        
        return `
🎯 SPECIFIC PAGE ANALYSIS REPORT (Enhanced with Scroll Depth)
==========================================

📄 PAGE: ${pageData.landingPage}
📅 Analysis Period: ${dateRange.startDate} to ${dateRange.endDate}

🏆 PERFORMANCE OVERVIEW
Overall Score: ${pageData.dwellTimeScore.toFixed(1)}/100 ${getPerformanceLevel(pageData.dwellTimeScore)}
Site Ranking: #${pageRanking} out of ${totalPages} pages

📊 KEY METRICS
Sessions: ${pageData.sessions.toLocaleString()}
Average Duration: ${formatDuration(pageData.averageSessionDuration)}
Bounce Rate: ${pageData.bounceRate.toFixed(1)}%
Engagement Rate: ${pageData.engagementRate.toFixed(1)}%
Pages per Session: ${pageData.pagesPerSession.toFixed(1)}

📜 SCROLL DEPTH ANALYSIS
Scroll Rate: ${pageData.scrollRate.toFixed(1)}% ${this.getScrollDepthLevel(pageData.scrollRate)}
Scrolled Users: ${pageData.scrolledUsers.toLocaleString()} out of ${pageData.sessions.toLocaleString()} sessions
Engagement Duration: ${formatDuration(pageData.avgEngagementDuration)}

🔍 COMPARISON TO SITE AVERAGE
Session Duration: ${getComparison(pageData.averageSessionDuration, siteAverages.avgSessionDuration, true)}
Bounce Rate: ${getComparison(pageData.bounceRate, siteAverages.avgBounceRate, false)}
Engagement Rate: ${getComparison(pageData.engagementRate, siteAverages.avgEngagementRate, true)}
Scroll Rate: ${getComparison(pageData.scrollRate, siteAverages.avgScrollRate, true)}
Engagement Duration: ${getComparison(pageData.avgEngagementDuration, siteAverages.avgEngagementDuration, true)}
Dwell Score: ${getComparison(pageData.dwellTimeScore, siteAverages.avgDwellTimeScore, true)}

📈 SITE BENCHMARKS
Site Avg Duration: ${formatDuration(siteAverages.avgSessionDuration)}
Site Avg Bounce Rate: ${siteAverages.avgBounceRate.toFixed(1)}%
Site Avg Engagement: ${siteAverages.avgEngagementRate.toFixed(1)}%
Site Avg Scroll Rate: ${siteAverages.avgScrollRate.toFixed(1)}%
Site Avg Engagement Duration: ${formatDuration(siteAverages.avgEngagementDuration)}
Site Avg Dwell Score: ${siteAverages.avgDwellTimeScore.toFixed(1)}/100

🔄 SIMILAR PAGES COMPARISON
${similarPages.length > 0 ? `Top performing similar pages:\n${similarPages.map(formatSimilarPage).join('\n')}` : 'No similar pages found for comparison'}

💡 SPECIFIC RECOMMENDATIONS
${recommendations.map((rec, index) => `${index + 1}. ${rec}`).join('\n')}

🎯 ACTION PLAN
${pageData.dwellTimeScore >= 80 ? 
    "✅ This page is performing excellently! Focus on maintaining quality and using it as a template for other pages." :
    pageData.dwellTimeScore >= 60 ?
    "🔧 Good performance with room for improvement. Implement 2-3 recommendations above." :
    pageData.dwellTimeScore >= 40 ?
    "⚠️ Average performance. Needs optimization - focus on content quality and user experience." :
    "🚨 Poor performance. Requires immediate attention - consider complete content overhaul."
}

📊 DETAILED BREAKDOWN
Page Type: ${this.getPageType(pageData.landingPage)}
Traffic Level: ${pageData.sessions >= 1000 ? 'High' : pageData.sessions >= 100 ? 'Medium' : 'Low'}
Scroll Performance: ${pageData.scrollRate >= 50 ? 'High Engagement' : pageData.scrollRate >= 25 ? 'Medium Engagement' : 'Low Engagement'}
Optimization Priority: ${pageData.sessions >= 1000 ? 'High Impact' : pageData.sessions >= 100 ? 'Medium Impact' : 'Low Impact'}

📜 SCROLL DEPTH INSIGHTS
• ${pageData.scrollRate >= 70 ? 'Excellent scroll depth - users are highly engaged with your content' : 
   pageData.scrollRate >= 50 ? 'Good scroll depth - most users read significant portions' :
   pageData.scrollRate >= 25 ? 'Average scroll depth - consider improving content structure' :
   'Poor scroll depth - content above-the-fold may not be compelling enough'}

• Average engagement duration per session: ${formatDuration(pageData.avgEngagementDuration)}

${pageData.sessions >= 1000 ? 
    "💰 HIGH IMPACT: This page receives significant traffic. Scroll depth improvements will substantially increase user engagement." :
    pageData.sessions >= 100 ?
    "📊 MEDIUM IMPACT: Moderate traffic page. Scroll improvements will have noticeable impact on engagement." :
    "📈 LOW IMPACT: Low traffic page. Consider improving visibility before optimizing scroll depth."
}
`;
    }
    
    formatResults(results) {
        const formatDuration = (seconds) => {
            const minutes = Math.floor(seconds / 60);
            const remainingSeconds = Math.floor(seconds % 60);
            return `${minutes}m ${remainingSeconds}s`;
        };
        const formatPage = (page) => {
            return `
📄 ${page.landingPage}
   Sessions: ${page.sessions.toLocaleString()}
   Avg Duration: ${formatDuration(page.averageSessionDuration)}
   Bounce Rate: ${page.bounceRate.toFixed(1)}%
   Engagement Rate: ${page.engagementRate.toFixed(1)}%
   Scroll Rate: ${page.scrollRate.toFixed(1)}%
   Engagement Duration: ${formatDuration(page.avgEngagementDuration)}
   Pages/Session: ${page.pagesPerSession.toFixed(1)}
   Dwell Score: ${page.dwellTimeScore.toFixed(1)}/100
`;
        };
        // Helper function to calculate average for a group
        const calculateGroupAverage = (pages, metric) => {
            if (pages.length === 0) return 0;
            return pages.reduce((sum, page) => sum + page[metric], 0) / pages.length;
        };
        
        // Helper function to calculate total sessions for a group
        const calculateGroupSessions = (pages) => {
            return pages.reduce((sum, page) => sum + page.sessions, 0);
        };
        
        return `
🚀 GA4 DWELL TIME & SCROLL DEPTH ANALYSIS REPORT
==========================================

📊 OVERVIEW
Total Landing Pages: ${results.totalPages}
Total Sessions: ${results.totalSessions.toLocaleString()}

📈 SITE AVERAGES
Average Session Duration: ${formatDuration(results.averages.avgSessionDuration)}
Average Bounce Rate: ${results.averages.avgBounceRate.toFixed(1)}%
Average Engagement Rate: ${results.averages.avgEngagementRate.toFixed(1)}%
Average Scroll Rate: ${results.averages.avgScrollRate.toFixed(1)}%
Average Engagement Duration: ${formatDuration(results.averages.avgEngagementDuration)}
Average Dwell Score: ${results.averages.avgDwellTimeScore.toFixed(1)}/100

📜 SCROLL DEPTH DISTRIBUTION
High Scroll (50%+): ${results.scrollDepthTiers.high.length} pages (${((results.scrollDepthTiers.high.length / results.totalPages) * 100).toFixed(1)}%)
  - Sessions: ${calculateGroupSessions(results.scrollDepthTiers.high).toLocaleString()}
  - Avg Scroll Rate: ${calculateGroupAverage(results.scrollDepthTiers.high, 'scrollRate').toFixed(1)}%
  - Avg Dwell Score: ${calculateGroupAverage(results.scrollDepthTiers.high, 'dwellTimeScore').toFixed(1)}/100

Medium Scroll (25-49%): ${results.scrollDepthTiers.medium.length} pages (${((results.scrollDepthTiers.medium.length / results.totalPages) * 100).toFixed(1)}%)
  - Sessions: ${calculateGroupSessions(results.scrollDepthTiers.medium).toLocaleString()}
  - Avg Scroll Rate: ${calculateGroupAverage(results.scrollDepthTiers.medium, 'scrollRate').toFixed(1)}%
  - Avg Dwell Score: ${calculateGroupAverage(results.scrollDepthTiers.medium, 'dwellTimeScore').toFixed(1)}/100

Low Scroll (<25%): ${results.scrollDepthTiers.low.length} pages (${((results.scrollDepthTiers.low.length / results.totalPages) * 100).toFixed(1)}%)
  - Sessions: ${calculateGroupSessions(results.scrollDepthTiers.low).toLocaleString()}
  - Avg Scroll Rate: ${calculateGroupAverage(results.scrollDepthTiers.low, 'scrollRate').toFixed(1)}%
  - Avg Dwell Score: ${calculateGroupAverage(results.scrollDepthTiers.low, 'dwellTimeScore').toFixed(1)}/100

🎯 PERFORMANCE TIERS BREAKDOWN
Excellent (80-100): ${results.performanceTiers.excellent.length} pages (${((results.performanceTiers.excellent.length / results.totalPages) * 100).toFixed(1)}%)
  - Sessions: ${calculateGroupSessions(results.performanceTiers.excellent).toLocaleString()}
  - Avg Score: ${calculateGroupAverage(results.performanceTiers.excellent, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.performanceTiers.excellent, 'scrollRate').toFixed(1)}%
  
Good (60-79): ${results.performanceTiers.good.length} pages (${((results.performanceTiers.good.length / results.totalPages) * 100).toFixed(1)}%)
  - Sessions: ${calculateGroupSessions(results.performanceTiers.good).toLocaleString()}
  - Avg Score: ${calculateGroupAverage(results.performanceTiers.good, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.performanceTiers.good, 'scrollRate').toFixed(1)}%
  
Average (40-59): ${results.performanceTiers.average.length} pages (${((results.performanceTiers.average.length / results.totalPages) * 100).toFixed(1)}%)
  - Sessions: ${calculateGroupSessions(results.performanceTiers.average).toLocaleString()}
  - Avg Score: ${calculateGroupAverage(results.performanceTiers.average, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.performanceTiers.average, 'scrollRate').toFixed(1)}%
  
Poor (0-39): ${results.performanceTiers.poor.length} pages (${((results.performanceTiers.poor.length / results.totalPages) * 100).toFixed(1)}%)
  - Sessions: ${calculateGroupSessions(results.performanceTiers.poor).toLocaleString()}
  - Avg Score: ${calculateGroupAverage(results.performanceTiers.poor, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.performanceTiers.poor, 'scrollRate').toFixed(1)}%

🌐 LANGUAGE PERFORMANCE ANALYSIS
English Pages: ${results.languageAnalysis.english.length} pages
  - Sessions: ${calculateGroupSessions(results.languageAnalysis.english).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.languageAnalysis.english, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.languageAnalysis.english, 'scrollRate').toFixed(1)}%
  - Avg Duration: ${formatDuration(calculateGroupAverage(results.languageAnalysis.english, 'averageSessionDuration'))}
  - Avg Engagement: ${calculateGroupAverage(results.languageAnalysis.english, 'engagementRate').toFixed(1)}%

Spanish Pages: ${results.languageAnalysis.spanish.length} pages
  - Sessions: ${calculateGroupSessions(results.languageAnalysis.spanish).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.languageAnalysis.spanish, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.languageAnalysis.spanish, 'scrollRate').toFixed(1)}%
  - Avg Duration: ${formatDuration(calculateGroupAverage(results.languageAnalysis.spanish, 'averageSessionDuration'))}
  - Avg Engagement: ${calculateGroupAverage(results.languageAnalysis.spanish, 'engagementRate').toFixed(1)}%

Other Languages: ${results.languageAnalysis.other.length} pages
  - Sessions: ${calculateGroupSessions(results.languageAnalysis.other).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.languageAnalysis.other, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.languageAnalysis.other, 'scrollRate').toFixed(1)}%
  - Avg Duration: ${formatDuration(calculateGroupAverage(results.languageAnalysis.other, 'averageSessionDuration'))}
  - Avg Engagement: ${calculateGroupAverage(results.languageAnalysis.other, 'engagementRate').toFixed(1)}%

📱 PAGE TYPE PERFORMANCE (with Scroll Depth)
Features Pages: ${results.pageTypes.features.length} pages
  - Sessions: ${calculateGroupSessions(results.pageTypes.features).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.pageTypes.features, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.pageTypes.features, 'scrollRate').toFixed(1)}%
  - Avg Duration: ${formatDuration(calculateGroupAverage(results.pageTypes.features, 'averageSessionDuration'))}

Blog Pages: ${results.pageTypes.blog.length} pages
  - Sessions: ${calculateGroupSessions(results.pageTypes.blog).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.pageTypes.blog, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.pageTypes.blog, 'scrollRate').toFixed(1)}%
  - Avg Duration: ${formatDuration(calculateGroupAverage(results.pageTypes.blog, 'averageSessionDuration'))}

Alternative Pages: ${results.pageTypes.alternatives.length} pages
  - Sessions: ${calculateGroupSessions(results.pageTypes.alternatives).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.pageTypes.alternatives, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.pageTypes.alternatives, 'scrollRate').toFixed(1)}%
  - Avg Duration: ${formatDuration(calculateGroupAverage(results.pageTypes.alternatives, 'averageSessionDuration'))}

Help Pages: ${results.pageTypes.help.length} pages
  - Sessions: ${calculateGroupSessions(results.pageTypes.help).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.pageTypes.help, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.pageTypes.help, 'scrollRate').toFixed(1)}%
  - Avg Duration: ${formatDuration(calculateGroupAverage(results.pageTypes.help, 'averageSessionDuration'))}

Transcription Pages: ${results.pageTypes.transcription.length} pages
  - Sessions: ${calculateGroupSessions(results.pageTypes.transcription).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.pageTypes.transcription, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.pageTypes.transcription, 'scrollRate').toFixed(1)}%
  - Avg Duration: ${formatDuration(calculateGroupAverage(results.pageTypes.transcription, 'averageSessionDuration'))}

🚦 TRAFFIC DISTRIBUTION
High Traffic (1000+ sessions): ${results.trafficDistribution.high.length} pages
  - Total Sessions: ${calculateGroupSessions(results.trafficDistribution.high).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.trafficDistribution.high, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.trafficDistribution.high, 'scrollRate').toFixed(1)}%
  - % of Total Traffic: ${((calculateGroupSessions(results.trafficDistribution.high) / results.totalSessions) * 100).toFixed(1)}%

Medium Traffic (100-999 sessions): ${results.trafficDistribution.medium.length} pages
  - Total Sessions: ${calculateGroupSessions(results.trafficDistribution.medium).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.trafficDistribution.medium, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.trafficDistribution.medium, 'scrollRate').toFixed(1)}%
  - % of Total Traffic: ${((calculateGroupSessions(results.trafficDistribution.medium) / results.totalSessions) * 100).toFixed(1)}%

Low Traffic (< 100 sessions): ${results.trafficDistribution.low.length} pages
  - Total Sessions: ${calculateGroupSessions(results.trafficDistribution.low).toLocaleString()}
  - Avg Dwell Score: ${calculateGroupAverage(results.trafficDistribution.low, 'dwellTimeScore').toFixed(1)}/100
  - Avg Scroll Rate: ${calculateGroupAverage(results.trafficDistribution.low, 'scrollRate').toFixed(1)}%
  - % of Total Traffic: ${((calculateGroupSessions(results.trafficDistribution.low) / results.totalSessions) * 100).toFixed(1)}%

🏆 TOP PERFORMING PAGES (Best Dwell Time & Scroll Depth)
${results.topPerformers.map(formatPage).join('')}

⚠️  POOR PERFORMING PAGES (Needs Improvement)
${results.poorPerformers.map(formatPage).join('')}

💡 DETAILED RECOMMENDATIONS

🎯 Priority Actions:
1. SCROLL DEPTH OPTIMIZATION: ${results.scrollDepthTiers.low.length} pages (${((results.scrollDepthTiers.low.length / results.totalPages) * 100).toFixed(1)}%) have poor scroll rates - focus on content structure and above-the-fold optimization
2. SPANISH CONTENT OPTIMIZATION: Your Spanish pages show ${calculateGroupAverage(results.languageAnalysis.spanish, 'dwellTimeScore').toFixed(1)} avg score vs ${calculateGroupAverage(results.languageAnalysis.english, 'dwellTimeScore').toFixed(1)} for English
3. HIGH-TRAFFIC FOCUS: ${results.trafficDistribution.high.length} pages drive ${((calculateGroupSessions(results.trafficDistribution.high) / results.totalSessions) * 100).toFixed(1)}% of traffic - optimize these first
4. FEATURE PAGES: ${results.pageTypes.features.length} feature pages have ${calculateGroupAverage(results.pageTypes.features, 'dwellTimeScore').toFixed(1)} avg score - major conversion impact

🔧 Technical Improvements:
5. SCROLL TRACKING: Pages with <25% scroll rate need immediate attention for above-the-fold content
6. ENGAGEMENT DURATION: Focus on pages with below-average engagement duration (${formatDuration(results.averages.avgEngagementDuration)})
7. Fix data quality issues with "(not set)" and blank page entries
8. Improve page load speed for better engagement rates
9. Add internal linking to increase pages per session (current avg: ${(results.totalSessions > 0 ? results.topPerformers.reduce((sum, page) => sum + page.pagesPerSession, 0) / results.topPerformers.length : 0).toFixed(1)})

📊 Content Strategy:
10. SCROLL DEPTH CORRELATION: High-scroll pages (${calculateGroupAverage(results.scrollDepthTiers.high, 'dwellTimeScore').toFixed(1)} avg score) vs Low-scroll pages (${calculateGroupAverage(results.scrollDepthTiers.low, 'dwellTimeScore').toFixed(1)} avg score)
11. Replicate successful patterns from top performers to poor performers
12. Focus on content depth - top performers average ${formatDuration(calculateGroupAverage(results.topPerformers, 'averageSessionDuration'))} vs ${formatDuration(calculateGroupAverage(results.poorPerformers, 'averageSessionDuration'))} for poor performers
13. A/B test different content formats and layouts
14. Consider user intent matching for better engagement
15. Improve visual hierarchy and content flow for better scroll progression

📈 Performance Monitoring:
16. Track improvements in the ${results.performanceTiers.poor.length} poor-performing pages
17. Monitor scroll depth improvements across all page types
18. Monitor bounce rate improvements (current poor performers: ${calculateGroupAverage(results.poorPerformers, 'bounceRate').toFixed(1)}%)
19. Set up automated alerts for pages dropping below 40 dwell score
20. Track correlation between scroll depth and conversion rates

📊 DWELL TIME SCORE EXPLANATION (Updated Algorithm)
The score now includes scroll depth (20% weight) and engagement duration (10% weight):
- Session Duration: 25% weight
- Engagement Rate: 25% weight  
- Scroll Rate: 20% weight
- Bounce Rate: 15% weight (inverted)
- Engagement Duration: 10% weight
- Pages per Session: 5% weight

Performance Levels:
- 80-100: Excellent dwell time and scroll engagement
- 60-79: Good dwell time, room for scroll improvement
- 40-59: Average dwell time, needs scroll optimization
- Below 40: Poor dwell time and scroll depth, immediate attention needed

💡 KEY INSIGHTS
• ${results.performanceTiers.excellent.length} pages (${((results.performanceTiers.excellent.length / results.totalPages) * 100).toFixed(1)}%) are performing excellently with high scroll engagement
• ${results.performanceTiers.poor.length} pages (${((results.performanceTiers.poor.length / results.totalPages) * 100).toFixed(1)}%) need immediate attention for both dwell time and scroll depth
• Scroll depth correlation: High-scroll pages average ${calculateGroupAverage(results.scrollDepthTiers.high, 'dwellTimeScore').toFixed(1)} dwell score vs ${calculateGroupAverage(results.scrollDepthTiers.low, 'dwellTimeScore').toFixed(1)} for low-scroll pages
• Top traffic sources represent ${((calculateGroupSessions(results.trafficDistribution.high) / results.totalSessions) * 100).toFixed(1)}% of total sessions
• Language performance varies: Spanish (${calculateGroupAverage(results.languageAnalysis.spanish, 'dwellTimeScore').toFixed(1)}) vs English (${calculateGroupAverage(results.languageAnalysis.english, 'dwellTimeScore').toFixed(1)})
• Average scroll rate across all pages: ${results.averages.avgScrollRate.toFixed(1)}%

🎯 SCROLL DEPTH SPECIFIC INSIGHTS
• ${results.scrollDepthTiers.high.length} pages achieve >50% scroll rate (${((results.scrollDepthTiers.high.length / results.totalPages) * 100).toFixed(1)}% of total)
• ${results.scrollDepthTiers.low.length} pages have <25% scroll rate (${((results.scrollDepthTiers.low.length / results.totalPages) * 100).toFixed(1)}% of total) - priority for optimization
• Strong correlation between scroll depth and overall engagement metrics
• Pages with high scroll rates tend to have ${((calculateGroupAverage(results.scrollDepthTiers.high, 'dwellTimeScore') - calculateGroupAverage(results.scrollDepthTiers.low, 'dwellTimeScore'))).toFixed(1)} points higher dwell scores
`;
    }
}
// Main execution function
async function main() {
    try {
        // Configuration
        const PROPERTY_ID = process.env.GA4_PROPERTY_ID || '314909228'; // Your GA4 property ID
        const CREDENTIALS_PATH = path.join(__dirname, 'ga4_credentials.json');
        const START_DATE = '30daysAgo'; // Change as needed
        const END_DATE = 'today';
        const LIMIT = 100; // Number of pages to analyze
        
        // Check for specific page parameter
        const specificPage = process.argv[2];
        
        if (specificPage) {
            console.log(`🔧 Starting GA4 Dwell Time Analysis for: ${specificPage}`);
            // Initialize analyzer
            const analyzer = new GA4DwellTimeAnalyzer(CREDENTIALS_PATH, PROPERTY_ID);
            // Run specific page analysis
            const results = await analyzer.analyzeSpecificPage(specificPage, START_DATE, END_DATE);
            // Display results
            console.log(analyzer.formatSpecificPageResults(results));
        } else {
        console.log('🔧 Starting GA4 Dwell Time Analysis...');
            console.log('💡 Tip: To analyze a specific page, use: node ga4-dwell-time-analyzer.js "/features/your-page"');
            console.log('');
        // Initialize analyzer
        const analyzer = new GA4DwellTimeAnalyzer(CREDENTIALS_PATH, PROPERTY_ID);
        // Run analysis
        const results = await analyzer.analyzeDwellTime(START_DATE, END_DATE, LIMIT);
        // Display results
        console.log(analyzer.formatResults(results));
        }
    }
    catch (error) {
        console.error('❌ Error running analysis:', error);
        process.exit(1);
    }
}
// Run the script
if (import.meta.url === `file://${process.argv[1]}`) {
    main();
}
export { GA4DwellTimeAnalyzer };
