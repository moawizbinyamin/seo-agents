# Feature Content Playbook

## CRITICAL: Create Master To-Do List Before Starting

**ALWAYS** create a comprehensive to-do list before beginning any feature page optimization to ensure nothing is missed. Use this master checklist to track progress systematically and DO NOT SKIP STEPS.

### Complete Feature Page Optimization To-Do List

**Phase 1: Research & Analysis**
- [ ] Identify correct page slug for target language (e.g., /pt/features/audio-summarizer)
- [ ] Run GSC Performance Analysis using advanced_gsc_analyzer.py for target page
- [ ] Run GA4 Dwell Time Analysis using ga4-dwell-time-analyzer.js for user engagement insights
- [ ] Prioritize keywords based on traffic potential: High-Impact (pos 4-10), Rising Stars, Striking Distance (pos 11-20)
- [ ] Set up dynamic research context with current date and year variables

**Phase 2: AI-Powered Research (Groq)**
- [ ] Research latest developments in feature category tools using Groq
- [ ] Research user intent and pain points for primary keyword using Groq
- [ ] Research top competing tools and their positioning using Groq
- [ ] Research Reddit and forum discussions about target keyword using Groq
- [ ] Research specific information needs for Rising Star keywords using Groq
- [ ] Research common use cases and workflows for target keyword using Groq
- [ ] Research technical requirements and integration needs using Groq
- [ ] Validate all research information for accuracy and currency

**Phase 3: Competitive Intelligence**
- [ ] Analyze SERP features (Featured Snippets, Video Carousels, People Also Ask, Image Packs)

**Phase 4: Content Strategy & Optimization**
- [ ] Calculate traffic potential for each keyword using Traffic Maximization Formula
- [ ] Select #1 highest-volume keyword for H1 field using traffic potential analysis
- [ ] Select popular secondary keyword from GSC for title field (positions 2-5, high CTR potential)
- [ ] Create single, natural phrase for both H1 and title (no dashes, colons, or separators)
- [ ] Write compelling meta description integrating top 3-5 keywords naturally
- [ ] Write one sentence byline explaining exactly what the feature does
- [ ] Create 3 concise feature benefits (2-3 words each)
- [ ] Verify microtool field references existing functionality only
- [ ] Set current date (2025-07-04) for date, updatedAt, and publishedAt fields

**Phase 5: Content Structure & Keywords**
- [ ] Create required H2 structure using top 2-4 keywords uniquely: Benefits, How It Works, Who This Is For, FAQ
- [ ] Use H3s for keywords ranked 5-10 in GSC analysis
- [ ] Create exactly 5 FAQ questions using People Also Ask data, structured as H3s with <50 word answers
- [ ] Integrate all unused top 10 keywords into byline, H3 sections, body content, and FAQ answers
- [ ] Optimize content for detected SERP features (videos, images, featured snippets)

**Phase 6: Conversion & User Experience**
- [ ] Add conversion-focused elements: multiple CTAs, social proof, risk reduction, urgency
- [ ] Structure content flow: Hook → Solution → Benefits → Social Proof → How It Works → Use Cases → FAQ → CTA

**Phase 7: Technical & Quality Assurance**
- [ ] NEVER change existing slug - preserve URL structure and SEO value
- [ ] Ensure no H1 tags in markdown content (title generates H1)
- [ ] Complete research & strategy quality checklist
- [ ] Complete content & SEO quality checklist
- [ ] Complete technical & governance quality checklist

**IMPORTANT**: Check off each item as you complete it. This ensures comprehensive optimization and prevents missing critical steps.

---

## Overview
This playbook is the definitive guide for creating and optimizing feature pages for the ScreenApp website. It combines data-driven GSC analysis with AI-powered research and competitive intelligence to create high-performing feature pages that maximize traffic, engagement, and conversions.

Our methodology is founded on two core principles:
1. **GSC Data-Driven Decisions**: Every optimization decision starts with Google Search Console analysis
2. **AI-Enhanced Research**: Leverage Groq for deep, current research on user intent and market landscape

---

## Part 1: Feature Content Strategy Framework

Feature pages serve a unique purpose in our content ecosystem - they must convert visitors while also ranking for high-intent keywords. Understanding this dual purpose is critical for success.

### A. Feature Page Keyword Intent Types
Feature pages primarily target commercial and transactional keyword intents:
1. **Tool-Specific Keywords**: "[tool name] online", "best [tool name]", "[tool name] free"
2. **Functional Keywords**: "how to [do task]", "[task] tool", "[task] software"
3. **Problem-Solution Keywords**: "[problem] solution", "fix [problem]", "solve [problem]"
4. **Comparison Keywords**: "[tool] vs [competitor]", "alternative to [tool]", "best [category] tool"

### B. Feature Page Success Metrics
Unlike blog posts, feature pages must balance SEO performance with conversion optimization:
- **SEO Metrics**: Rankings, impressions, CTR, organic traffic growth
- **Conversion Metrics**: Trial signups, feature engagement, user activation
- **User Experience**: Time on page, bounce rate, internal link clicks

---

## Part 2: Comprehensive Research & Analysis

Before optimizing any feature page, conduct a comprehensive research process combining GSC data and AI research.

### Step 1: GSC Performance Analysis

#### Language-Specific Slug Analysis
Identify the correct page slug for the target language:

**Slug Format Examples:**
- **Portuguese**: `/pt/features/audio-summarizer`
- **English**: `screenapp.io/features/audio-summarizer` 
- **Spanish**: `/es/features/audio-summarizer`
- **French**: `/fr/features/audio-summarizer`
- **German**: `/de/features/audio-summarizer`

#### Advanced GSC Data Collection
Use the advanced analyzer for comprehensive optimization insights:

```bash
# For Portuguese pages
python scripts/advanced_gsc_analyzer.py --page "/pt/features/audio-summarizer"

# For English pages  
python scripts/advanced_gsc_analyzer.py --page "screenapp.io/features/audio-summarizer"

# For Spanish pages
python scripts/advanced_gsc_analyzer.py --page "/es/features/audio-summarizer"
```

#### GSC Analysis Goals
The advanced script provides critical insights:
- **Momentum Analysis**: "Rising Stars" (improving keywords) and "Fading Giants" (declining keywords)
- **Striking Distance**: Keywords in positions 11-20 with high impression volume
- **SERP Analysis**: Detected features like "Video Carousel" or "People Also Ask"
- **PAA Questions**: Real questions Google shows for top keywords
- **Top Keywords**: Standard performance analysis over 90 days

#### Keyword Opportunity Identification
Prioritize keywords based on **highest potential traffic** combined with **realistic improvement potential**:
- **High-Impact Keywords**: High impressions + positions 4-10 (quick wins)
- **Rising Stars**: Keywords showing upward momentum (capitalize on trends)
- **Striking Distance**: Positions 11-20 with high volume (page 1 opportunities)
- **Current Performers**: Protect and enhance existing high-click keywords

### Step 1.5: GA4 Dwell Time Analysis

Analyze user engagement patterns to understand content performance and identify optimization opportunities.

**GA4 Analysis Command:**
```bash
cd scripts
node ga4-dwell-time-analyzer.js "/features/[feature-name]"
```

**Key Metrics to Extract:**
- **Engagement Score**: Overall user satisfaction and content quality indicator
- **Performance Ranking**: How the feature page compares to similar pages
- **User Behavior**: Session duration, bounce rate, conversion patterns
- **Scroll Depth**: How far users scroll before leaving the page
- **Optimization Recommendations**: Specific suggestions for improving engagement

**Feature Page Scroll Depth Analysis Rules:**
- **High scroll depth (>75%)**: Micro tool is relevant, users want detailed information
- **Medium scroll depth (25-75%)**: Micro tool partially matches intent, optimize positioning
- **Low scroll depth (<25%)**: Micro tool mismatch, users expected different functionality
- **Quick bounce after micro tool**: Tool doesn't solve their specific problem
- **Scroll past micro tool to content**: Users need more context before engaging with tool

**Integration with Content Strategy:**
- **Low Engagement**: Focus on clearer value propositions and better content structure
- **High Bounce Rate**: Improve page loading speed and initial content hook
- **Below Average Performance**: Enhance content depth and user experience elements
- **Strong Performers**: Analyze successful patterns for replication across other pages

### Step 2: AI-Powered Research with Groq

With your GSC keyword data, conduct comprehensive research to understand user intent, market landscape, and content opportunities.

#### Set Up Dynamic Research Context
```bash
# Always use dynamic date generation
CURRENT_DATE=$(date +"%B %Y")  # e.g., "July 2025"
CURRENT_YEAR=$(date +"%Y")     # e.g., "2025"
```

#### Comprehensive Feature Research Sequence
Execute this research sequence for every feature page optimization:

```bash
cd scripts

# 1. Current market landscape and recent developments
python groq_research.py "What are the latest developments in [feature category] tools as of ${CURRENT_DATE}? Include new features, pricing changes, and market trends."

# 2. User intent and pain point analysis
python groq_research.py "When people search for '[primary keyword]', what specific problems are they trying to solve? What are their main pain points and desired outcomes?"

# 3. Competitive landscape analysis
python groq_research.py "What are the top competing tools for '[primary keyword]' in ${CURRENT_DATE}? What features do they offer and how do they position themselves?"

# 4. Feature-specific user discussions
python groq_research.py "Search Reddit and forum discussions about '[primary keyword]' in ${CURRENT_DATE} - what are people saying about existing tools? What features do they wish existed?"

# 5. Rising star keyword research
python groq_research.py "What specific information are people looking for when they search for '[rising star keyword]'? What would make them choose one tool over another?"

# 6. Use case and workflow analysis
python groq_research.py "What are the most common use cases and workflows for '[primary keyword]'? How do professionals typically use these tools in their daily work?"

# 7. Technical requirements and integration needs
python groq_research.py "What technical requirements, integrations, or compatibility needs do users have when searching for '[primary keyword]'? What deal-breakers exist?"
```

#### Advanced Research Validation
**CRITICAL**: Validate all information for accuracy and currency:
- **Feature Accuracy**: Verify current capabilities, limitations, and recent updates
- **Pricing Validation**: Confirm current pricing, plan changes, and feature availability
- **Competitive Intelligence**: Cross-reference competitor claims with user experiences
- **Technical Specifications**: Validate compatibility, requirements, and performance claims



---

## Part 3: Feature Content Structure & Optimization

### A. H1 and Title Optimization Strategy (Dual-Field Approach)
**CRITICAL**: We now use separate H1 and title fields for maximum SEO flexibility.

**H1 Field Requirements (On-Page Display):**
1. **Use the #1 highest-volume keyword** from GSC analysis
2. **Keep it clean and simple** - Just the tool name like "AI Summarizer" or "Video Summarizer"
3. **This is what users see on the page** - Make it clear and professional
4. **No modifiers needed** - Avoid "free", "online", "best" in the H1

**Title Field Requirements (Search Results):**
1. **Use a popular secondary keyword** from positions 2-5 in GSC
2. **Optimize for CTR** - Include modifiers like "Free", "Online", "Best", "AI-Powered"
3. **Target search intent** - Match what users are searching for
4. **Keep it compelling** - This appears in search results and browser tabs
5. **Include current year if relevant** - "Free AI Summarizer 2025" if it fits naturally

**H1 and Title Selection Methodology:**
**CRITICAL**: Use a two-pronged approach for maximum SEO impact.

**For H1 Field:**
1. **#1 Highest Volume Keyword**: Choose the keyword with maximum traffic potential
2. **Clean Version**: Use the simplest form without modifiers
3. **Brand-Worthy**: This represents your tool on the page
4. **Example**: "AI Summarizer" if that's your #1 keyword

**For Title Field:**
1. **Secondary High-Performer**: Keywords ranking 2-5 with good CTR potential
2. **Add Search Modifiers**: Include "Free", "Online", "Best" based on GSC data
3. **CTR Optimization**: More descriptive to entice clicks from SERPs
4. **Example**: "Free Online AI Summarizer Tool" targeting a related keyword

**Traffic Maximization Formula:**
```
Potential Traffic = Target Impressions × Expected CTR at Target Position

Example Analysis:
- "audio joiner" - 3,919 impressions × 15% CTR (pos 5) = 588 potential clicks
- "audio joiner online" - 1,082 impressions × 25% CTR (pos 3) = 270 potential clicks

Decision: Choose "Audio Joiner" - 2.2x more traffic potential
```

**When to Choose Lower-Volume Keywords:**
- Main keyword is completely unrelated to your feature
- Competition is impossibly strong (dominated by Wikipedia, major brands)
- Lower-volume keyword has 10x better conversion rates

**Title Structure Rules:**
- **Single phrase only** - no dashes, colons, or separators
- **Natural keyword placement** - use exact GSC keywords as they appear in searches
- **Concise and direct** - typically 2-4 words for feature pages
- **Avoid redundancy** - don't repeat the same concept multiple times

### B. Required Feature Page Structure

#### Frontmatter Optimization
```yaml
---
title: "Secondary keyword phrase optimized for CTR (e.g., 'Free Online AI Summarizer')"
h1: "#1 highest-volume keyword, clean and simple (e.g., 'AI Summarizer')"
slug: "clean-kebab-case-slug"
description: "Compelling description with top 3-5 keywords naturally integrated"
byline: "One sentence explaining exactly what the feature does"
features:
  - "Benefit 1"
  - "Benefit 2" 
  - "Benefit 3"
microtool: "existing-microtool-name"
date: "2025-07-04"
updatedAt: "2025-07-04"
publishedAt: "2025-07-04"
---
```

#### Content Structure Requirements
**IMPORTANT**: The Markdown file should NOT contain an H1 tag (`#`). The page `<h1>` is generated from the frontmatter `h1` field. Content must start with H2 (`##`).

**Required H2 Structure:**
1. **H2 "How to [Keyword]" or "How to Use [Keyword]"** (using top keyword, optimize for featured snippets)
2. **H2 "Benefits of [Keyword]" or "Why Use [Keyword]"** (using second highest keyword)
3. **H2 "Who This Is For" or "Who Needs [Keyword]"** (using keyword variation)
4. **H2 FAQ Section** (with H3 questions using GSC/PAA data)

**H2 Requirements:**
- **Use top 2-4 highest-volume keywords** from GSC data, one per H2
- **Each keyword must be used uniquely** in different H2s
- **Integrate keywords naturally** within meaningful section titles
- **Prioritize "Rising Stars" and "Striking Distance" keywords** for maximum impact
- **Titles can be flexible** - adapt the structure while ensuring target keywords are prominently featured

### C. H3 Optimization Strategy
- **Use for keywords ranked 5-10** in your GSC analysis
- **Include semantic variations** and secondary high-value terms
- **Address "Fading Giants"** with fresh content to re-engage those keywords
- **Maintain natural content flow** while hitting keyword targets

### D. FAQ Section Strategy
**CRITICAL**: FAQ section is essential for capturing featured snippets and long-tail traffic.

**FAQ Requirements:**
- **Exactly 5 questions** addressing real user queries
- **Use "People Also Ask" data** from advanced GSC analyzer when available
- **Structure as H3 questions** for proper hierarchy
- **Keep answers under 50 words** for featured snippet optimization
- **Include exact keywords** from GSC data in question format

**Question Format Examples:**
- "How does [exact keyword] work?"
- "What is the best [exact keyword] for [use case]?"
- "Is [exact keyword] free to use?"

### E. Keyword Integration Requirements
**All unused keywords in top 10 must be integrated into:**
- **Byline**: Natural explanation of the feature
- **H3 sections**: Secondary topics and use cases
- **Content body**: Benefits, explanations, and examples
- **FAQ answers**: Natural integration within responses

### F. SERP-Aware Content Prioritization
Based on SERP analysis, prioritize content formats:
- **Video Carousel detected**: Ensure prominent, well-optimized demo video
- **Image Pack detected**: Add high-quality images with keyword-rich alt text
- **People Also Ask detected**: FAQ section becomes highest priority
- **Featured Snippets available**: Structure how-to content with numbered lists

---

## Part 4: Advanced Optimization Techniques

### A. Conversion-Focused Content Design
Feature pages must balance SEO with conversion optimization:

**Content Flow Strategy:**
1. **Hook**: Address user pain point immediately
2. **Solution**: Present ScreenApp feature as the answer
3. **Benefits**: Specific advantages over alternatives
4. **Social Proof**: Usage statistics, testimonials
5. **How It Works**: Step-by-step process
6. **Use Cases**: Specific scenarios and workflows
7. **FAQ**: Address objections and concerns
8. **CTA**: Clear next steps for trial signup

**Conversion Elements:**
- **Multiple CTAs**: Primary and secondary calls-to-action
- **Social Proof**: "Trusted by 2M+ users" statistics
- **Risk Reduction**: "Free trial, no credit card required"
- **Urgency**: Limited-time offers or feature highlights

### B. Technical SEO Optimization
- **Schema Markup**: Implement SoftwareApplication schema
- **Page Speed**: Optimize images and loading times
- **Mobile Experience**: Ensure responsive design
- **Internal Linking**: Connect to related features and blog posts

### C. Content Freshness Strategy
- **Regular Updates**: Quarterly content refreshes based on GSC performance
- **Feature Updates**: Add new capabilities as they're released
- **Market Changes**: Update competitive comparisons
- **User Feedback**: Incorporate common questions and use cases

---

## Part 5: Performance Monitoring & Optimization

### A. Key Performance Indicators
**SEO Metrics:**
- **Rankings**: Track positions for top 10 keywords
- **Organic Traffic**: Monitor growth trends
- **CTR**: Improve click-through rates from search
- **Impressions**: Measure visibility growth

**Conversion Metrics:**
- **Trial Signups**: Direct conversions from feature pages
- **Feature Engagement**: Usage of highlighted features
- **User Activation**: Progression from trial to paid
- **Internal Link Performance**: Clicks to related content

### B. Continuous Optimization Process
**Monthly Reviews:**
1. **GSC Performance Analysis**: Track keyword movements
2. **Conversion Rate Analysis**: Identify optimization opportunities
3. **Competitive Monitoring**: Watch for new features or positioning
4. **User Feedback Integration**: Address common questions or concerns

**Quarterly Deep Optimization:**
1. **Full Research Refresh**: Re-run GSC and Groq analysis
2. **Content Audit**: Update outdated information and add new insights
3. **A/B Testing**: Test title variations, CTA placement, content structure
4. **Technical Review**: Ensure optimal performance and user experience

### C. Optimization Triggers
Proactively optimize when:
- **Rankings drop** below position 5 for primary keywords
- **New competitor** enters the market with strong positioning
- **ScreenApp adds** relevant new features to highlight
- **Significant increase** in search volume for target keywords
- **"Rising Star" keywords** show sustained momentum

---

## Part 6: Quality Assurance & Governance

### A. Content Preservation Rules
**NEVER change these elements:**
1. **Slugs**: Preserve URL structure and SEO value [[memory:617662]] [[memory:617664]]
2. **Core functionality**: Maintain technical integrations
3. **Keyword integrity**: Use exact terms from GSC data

**ALWAYS update these elements:**
1. **Dates**: Current date for freshness signals
2. **Descriptions**: Optimize for CTR with target keywords
3. **Content accuracy**: Ensure all information is current

### B. Language-Specific Considerations
**Keyword Usage Rules:**
- **Use exact language** from GSC data for that locale
- **Never translate** keyword phrases - use as searched
- **Maintain cultural relevance** for local markets
- **Ensure grammatical correctness** while preserving search terms

### C. Pre-Publication Quality Checklist
**Research & Strategy:**
- [ ] GSC analysis completed with keyword prioritization
- [ ] Comprehensive Groq research conducted and validated
- [ ] All facts and features verified as current

**Content & SEO:**
- [ ] H1 field uses #1 keyword in clean, simple format
- [ ] Title field uses secondary keyword optimized for CTR
- [ ] Meta description includes top 3-5 keywords naturally
- [ ] Required H2 structure implemented with unique keyword usage
- [ ] FAQ section includes 5 real questions with concise answers
- [ ] All top 10 keywords integrated throughout content
- [ ] SERP features optimized based on analysis

**Technical & Governance:**
- [ ] Frontmatter complete with all required fields including h1 and title
- [ ] H1 field contains clean #1 keyword
- [ ] Title field contains CTR-optimized secondary keyword
- [ ] Current dates used for freshness signals
- [ ] Slug preserved (for updates) or clean/timeless (for new pages)
- [ ] Microtool field references existing functionality only
- [ ] Content structure follows required H2/H3 hierarchy
- [ ] No H1 tags in markdown content (h1 field generates H1)

This playbook ensures feature pages achieve maximum SEO performance while maintaining high conversion rates through strategic, data-driven optimization. 