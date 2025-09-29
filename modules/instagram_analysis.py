#!/usr/bin/env python3
"""
Instagram Comprehensive Analysis Module
All the deep analysis capabilities we developed for Instagram
"""

import pandas as pd
import numpy as np
import re
from typing import Dict

def clean_numeric(value):
    if pd.isna(value):
        return 0
    if isinstance(value, str):
        return pd.to_numeric(value.replace(',', ''), errors='coerce')
    return pd.to_numeric(value, errors='coerce')

def extract_hashtags(text):
    if pd.isna(text):
        return []
    return re.findall(r'#\w+', str(text))

def analyze_instagram_comprehensive(data: pd.DataFrame) -> Dict:
    """
    Comprehensive Instagram analysis including all insights we developed:
    - Posts vs Reels vs Stories breakdown
    - Hashtag effectiveness analysis
    - Optimal timing insights
    - Content format performance
    - Strategic recommendations
    """
    
    if len(data) == 0:
        return {
            'summary': {'posts': 0, 'total_engagement': 0, 'avg_engagement': 0},
            'insights': [],
            'recommendations': []
        }
    
    # Clean data
    data = data.copy()
    for col in ['Engagements', 'Reach', 'Impressions', 'Likes', 'Comments', 'Shares', 'Saves']:
        if col in data.columns:
            data[col] = data[col].apply(clean_numeric)
    
    results = {
        'summary': {
            'total_content': len(data),
            'total_engagement': int(data['Engagements'].sum()),
            'avg_engagement': round(float(data['Engagements'].mean()), 1),
            'total_reach': int(data['Reach'].sum()) if 'Reach' in data.columns else 0
        },
        'content_analysis': {},
        'strategic_insights': [],
        'performance_patterns': {},
        'optimization_opportunities': []
    }
    
    # INSTAGRAM POST TYPE ANALYSIS (Posts vs Reels vs Stories)
    if 'Post Type' in data.columns:
        post_type_analysis = {}
        strategic_content_engagement = 0
        stories_reach = 0
        
        for post_type in data['Post Type'].unique():
            if pd.notna(post_type):
                type_data = data[data['Post Type'] == post_type]
                
                analysis = {
                    'count': len(type_data),
                    'total_engagement': int(type_data['Engagements'].sum()),
                    'avg_engagement': round(float(type_data['Engagements'].mean()), 1),
                    'total_reach': int(type_data['Reach'].sum()) if 'Reach' in type_data.columns else 0
                }
                
                # Add type-specific insights
                if post_type in ['Post', 'Reel']:
                    strategic_content_engagement += analysis['total_engagement']
                elif post_type == 'Story':
                    stories_reach += analysis['total_reach']
                
                post_type_analysis[post_type] = analysis
        
        results['content_analysis']['post_types'] = post_type_analysis
        
        # Strategic content summary (Posts + Reels)
        strategic_posts = data[data['Post Type'].isin(['Post', 'Reel'])]
        if len(strategic_posts) > 0:
            results['content_analysis']['strategic_content'] = {
                'count': len(strategic_posts),
                'total_engagement': int(strategic_posts['Engagements'].sum()),
                'avg_engagement': round(float(strategic_posts['Engagements'].mean()), 1),
                'percentage_of_total': round(len(strategic_posts) / len(data) * 100, 1)
            }
            
            results['strategic_insights'].append(f"Strategic content (Posts + Reels): {len(strategic_posts)} posts with {strategic_posts['Engagements'].mean():.0f} avg engagement")
        
        # Stories strategy analysis
        stories = data[data['Post Type'] == 'Story']
        if len(stories) > 0:
            results['content_analysis']['stories_strategy'] = {
                'count': len(stories),
                'total_reach': int(stories['Reach'].sum()) if 'Reach' in stories.columns else 0,
                'avg_reach_per_story': round(float(stories['Reach'].mean()), 1) if 'Reach' in stories.columns else 0,
                'engagement_rate': round(len(stories[stories['Engagements'] > 0]) / len(stories) * 100, 1)
            }
            
            results['strategic_insights'].append(f"Stories strategy: {len(stories)} stories with {stories['Reach'].mean():,.0f} avg reach for daily engagement")
    
    # HASHTAG EFFECTIVENESS ANALYSIS (Our key discovery!)
    posts_with_content = data[data['Post'].notna() & (data['Post'].astype(str).str.strip() != '')]
    if len(posts_with_content) > 0:
        posts_with_hashtags = posts_with_content[posts_with_content['Post'].str.contains('#', na=False)]
        posts_without_hashtags = posts_with_content[~posts_with_content['Post'].str.contains('#', na=False)]
        
        hashtag_analysis = {
            'with_hashtags': {
                'count': len(posts_with_hashtags),
                'avg_engagement': round(float(posts_with_hashtags['Engagements'].mean()), 1) if len(posts_with_hashtags) > 0 else 0
            },
            'without_hashtags': {
                'count': len(posts_without_hashtags),
                'avg_engagement': round(float(posts_without_hashtags['Engagements'].mean()), 1) if len(posts_without_hashtags) > 0 else 0
            }
        }
        
        results['content_analysis']['hashtag_effectiveness'] = hashtag_analysis
        
        # Calculate hashtag impact
        if len(posts_with_hashtags) > 0 and len(posts_without_hashtags) > 0:
            impact_multiplier = hashtag_analysis['with_hashtags']['avg_engagement'] / hashtag_analysis['without_hashtags']['avg_engagement'] if hashtag_analysis['without_hashtags']['avg_engagement'] > 0 else 0
            results['strategic_insights'].append(f"Hashtag impact: {hashtag_analysis['with_hashtags']['avg_engagement']:.0f} vs {hashtag_analysis['without_hashtags']['avg_engagement']:.0f} avg engagement ({impact_multiplier:.0f}x better)")
            
            if impact_multiplier > 5:
                results['optimization_opportunities'].append("Critical: Mandate hashtags on all posts (massive engagement boost identified)")
    
    # CONTENT FORMAT PERFORMANCE ANALYSIS
    content_format_performance = {}
    for content_type in data['Content Type'].unique():
        if pd.notna(content_type):
            ct_data = data[data['Content Type'] == content_type]
            content_format_performance[content_type] = {
                'count': len(ct_data),
                'avg_engagement': round(float(ct_data['Engagements'].mean()), 1),
                'total_engagement': int(ct_data['Engagements'].sum()),
                'avg_reach': round(float(ct_data['Reach'].mean()), 1) if 'Reach' in ct_data.columns else 0
            }
    
    results['content_analysis']['format_performance'] = content_format_performance
    
    # Identify best performing format
    if content_format_performance:
        best_format = max(content_format_performance.items(), key=lambda x: x[1]['avg_engagement'])
        results['strategic_insights'].append(f"Best content format: {best_format[0]} ({best_format[1]['avg_engagement']:.0f} avg engagement)")
        
        if best_format[1]['avg_engagement'] > 500:
            results['optimization_opportunities'].append(f"Scale {best_format[0]} format (high-impact content type)")
    
    # TIMING OPTIMIZATION ANALYSIS
    if 'Date' in data.columns and len(data) > 0:
        data_copy = data.copy()
        data_copy['hour'] = data_copy['Date'].dt.hour
        data_copy['day_of_week'] = data_copy['Date'].dt.day_name()
        
        # Hourly performance
        hourly_performance = data_copy.groupby('hour')['Engagements'].agg(['count', 'mean']).round(1)
        hourly_performance = hourly_performance[hourly_performance['count'] >= 2]  # Min 2 posts
        best_hours = hourly_performance.sort_values('mean', ascending=False).head(3)
        
        results['performance_patterns']['optimal_timing'] = {
            'best_hours': {f"{int(hour):02d}:00": float(row['mean']) for hour, row in best_hours.iterrows()},
            'posting_distribution': hourly_performance['count'].to_dict()
        }
        
        if len(best_hours) > 0:
            top_hour = best_hours.index[0]
            top_engagement = best_hours.iloc[0]['mean']
            results['strategic_insights'].append(f"Peak posting time: {top_hour:02d}:00 ({top_engagement:.0f} avg engagement)")
            
            if top_engagement > data['Engagements'].mean() * 1.5:
                results['optimization_opportunities'].append(f"Optimize posting for {top_hour:02d}:00 window (50%+ better performance)")
        
        # Weekly patterns
        weekly_performance = data_copy.groupby('day_of_week')['Engagements'].mean().round(1)
        best_days = weekly_performance.nlargest(3)
        
        results['performance_patterns']['weekly_optimization'] = best_days.to_dict()
        results['strategic_insights'].append(f"Best posting days: {', '.join(best_days.index[:2])} ({best_days.values[0]:.0f} avg engagement)")
    
    # ENGAGEMENT QUALITY ANALYSIS
    if all(col in data.columns for col in ['Likes', 'Comments', 'Shares']):
        total_likes = data['Likes'].sum()
        total_comments = data['Comments'].sum()
        total_shares = data['Shares'].sum()
        total_engagement = data['Engagements'].sum()
        
        if total_engagement > 0:
            engagement_composition = {
                'likes_percentage': round(total_likes / total_engagement * 100, 1),
                'comments_percentage': round(total_comments / total_engagement * 100, 1),
                'shares_percentage': round(total_shares / total_engagement * 100, 1)
            }
            
            results['performance_patterns']['engagement_quality'] = engagement_composition
            
            # Deep engagement analysis
            deep_engagement_rate = (total_comments + total_shares) / total_engagement * 100
            results['strategic_insights'].append(f"Deep engagement rate: {deep_engagement_rate:.1f}% (comments + shares)")
            
            if engagement_composition['comments_percentage'] > 10:
                results['optimization_opportunities'].append("Strong discussion generation - content sparking meaningful conversations")
    
    # PERFORMANCE TIER ANALYSIS
    if len(data) > 5:
        # Define performance tiers
        q75 = data['Engagements'].quantile(0.75)
        q25 = data['Engagements'].quantile(0.25)
        
        high_performers = data[data['Engagements'] >= q75]
        low_performers = data[data['Engagements'] <= q25]
        
        results['performance_patterns']['content_tiers'] = {
            'high_performers': {
                'count': len(high_performers),
                'threshold': round(q75, 0),
                'avg_engagement': round(float(high_performers['Engagements'].mean()), 1)
            },
            'low_performers': {
                'count': len(low_performers),
                'threshold': round(q25, 0),
                'avg_engagement': round(float(low_performers['Engagements'].mean()), 1)
            }
        }
        
        # Analyze what makes content successful
        if len(high_performers) > 0:
            high_content_types = high_performers['Content Type'].value_counts().to_dict()
            results['strategic_insights'].append(f"High-performer content types: {dict(list(high_content_types.items())[:2])}")
    
    # STRATEGIC RECOMMENDATIONS BASED ON DATA
    recommendations = []
    
    # Volume vs quality recommendations
    if 'content_analysis' in results and 'strategic_content' in results['content_analysis']:
        strategic_ratio = results['content_analysis']['strategic_content']['percentage_of_total']
        if strategic_ratio < 30:
            recommendations.append("Consider reducing Stories volume to focus on strategic content (Posts/Reels)")
        elif strategic_ratio > 80:
            recommendations.append("Consider adding Stories for daily audience engagement")
    
    # Hashtag recommendations
    if 'hashtag_effectiveness' in results.get('content_analysis', {}):
        hashtag_data = results['content_analysis']['hashtag_effectiveness']
        no_hashtag_posts = hashtag_data['without_hashtags']['count']
        if no_hashtag_posts > 0:
            recommendations.append(f"Implement hashtag strategy for {no_hashtag_posts} posts currently without hashtags")
    
    # Format recommendations
    if 'format_performance' in results.get('content_analysis', {}):
        formats = results['content_analysis']['format_performance']
        best_format = max(formats.items(), key=lambda x: x[1]['avg_engagement'])
        if best_format[1]['count'] < 5 and best_format[1]['avg_engagement'] > 300:
            recommendations.append(f"Scale {best_format[0]} format (only {best_format[1]['count']} posts but {best_format[1]['avg_engagement']:.0f} avg engagement)")
    
    results['recommendations'] = recommendations
    
    return results

def generate_instagram_insights(analysis_data: Dict) -> str:
    """Generate readable Instagram insights from analysis data."""
    
    insights = []
    
    # Content strategy insights
    if 'content_analysis' in analysis_data:
        if 'post_types' in analysis_data['content_analysis']:
            post_types = analysis_data['content_analysis']['post_types']
            insights.append(f"Content Strategy: {len(post_types)} content types used")
            
            for post_type, metrics in post_types.items():
                insights.append(f"  {post_type}: {metrics['count']} posts, {metrics['avg_engagement']:.0f} avg engagement")
        
        # Hashtag insights
        if 'hashtag_effectiveness' in analysis_data['content_analysis']:
            hashtag_data = analysis_data['content_analysis']['hashtag_effectiveness']
            with_hash = hashtag_data['with_hashtags']
            without_hash = hashtag_data['without_hashtags']
            
            if with_hash['count'] > 0 and without_hash['count'] > 0:
                improvement = (with_hash['avg_engagement'] / without_hash['avg_engagement']) if without_hash['avg_engagement'] > 0 else 0
                insights.append(f"Hashtag Strategy: {improvement:.0f}x better engagement with hashtags ({with_hash['avg_engagement']:.0f} vs {without_hash['avg_engagement']:.0f})")
    
    # Performance insights
    if 'performance_patterns' in analysis_data:
        if 'optimal_timing' in analysis_data['performance_patterns']:
            timing = analysis_data['performance_patterns']['optimal_timing']
            best_hours = list(timing['best_hours'].keys())[:2]
            insights.append(f"Optimal Timing: {', '.join(best_hours)} show peak engagement")
        
        if 'engagement_quality' in analysis_data['performance_patterns']:
            quality = analysis_data['performance_patterns']['engagement_quality']
            deep_rate = quality.get('comments_percentage', 0) + quality.get('shares_percentage', 0)
            insights.append(f"Engagement Quality: {deep_rate:.1f}% deep engagement (comments + shares)")
    
    # Recommendations
    if 'recommendations' in analysis_data and analysis_data['recommendations']:
        insights.append("Key Recommendations:")
        for rec in analysis_data['recommendations'][:3]:
            insights.append(f"  • {rec}")
    
    return '\n'.join(insights)

if __name__ == "__main__":
    # Test with sample data
    print("Instagram Analysis Module - Test Mode")
    sample_data = pd.DataFrame({
        'Date': ['2025-09-21'] * 5,
        'Engagements': [100, 200, 50, 300, 150],
        'Content Type': ['Video', 'Photo', 'Video', 'Carousel', 'Photo'],
        'Post Type': ['Reel', 'Post', 'Story', 'Post', 'Story'],
        'Post': ['Test #hashtag', 'Test post', '', 'Carousel #test', ''],
        'Reach': [1000, 2000, 500, 3000, 800]
    })
    
    results = analyze_instagram_comprehensive(sample_data)
    insights = generate_instagram_insights(results)
    
    print("Sample Analysis Results:")
    print(insights)
