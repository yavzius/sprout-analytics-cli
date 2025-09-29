#!/usr/bin/env python3
"""
TikTok Comprehensive Analysis Module
Viral content and algorithm optimization analysis
"""

import pandas as pd
import numpy as np
import re
from typing import Dict
from collections import Counter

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

def analyze_tiktok_comprehensive(data: pd.DataFrame) -> Dict:
    """
    Comprehensive TikTok analysis including:
    - Viral content identification and analysis
    - For You Page algorithm performance
    - Hashtag strategy optimization
    - Engagement rate analysis
    - Topic performance patterns
    """
    
    if len(data) == 0:
        return {
            'summary': {'videos': 0, 'total_engagement': 0, 'avg_engagement': 0},
            'insights': [],
            'recommendations': []
        }
    
    # Clean data
    data = data.copy()
    for col in ['Engagements', 'Video Views', 'Reach', 'Likes', 'Comments', 'Shares', 'For You Video Views']:
        if col in data.columns:
            data[col] = data[col].apply(clean_numeric)
    
    results = {
        'summary': {
            'total_videos': len(data),
            'total_engagement': int(data['Engagements'].sum()),
            'avg_engagement': round(float(data['Engagements'].mean()), 1),
            'total_views': int(data['Video Views'].sum()) if 'Video Views' in data.columns else 0
        },
        'viral_analysis': {},
        'algorithm_performance': {},
        'hashtag_strategy': {},
        'content_insights': [],
        'recommendations': []
    }
    
    # VIRAL CONTENT ANALYSIS
    if 'Video Views' in data.columns:
        data_copy = data.copy()
        data_copy['engagement_rate'] = (data_copy['Engagements'] / data_copy['Video Views'] * 100).fillna(0)
        
        # Viral thresholds
        highly_viral = data_copy[data_copy['engagement_rate'] >= 10.0]  # 10%+ = highly viral
        viral = data_copy[(data_copy['engagement_rate'] >= 5.0) & (data_copy['engagement_rate'] < 10.0)]  # 5-10% = viral
        normal = data_copy[data_copy['engagement_rate'] < 5.0]  # <5% = normal
        
        results['viral_analysis'] = {
            'total_views': int(data_copy['Video Views'].sum()),
            'avg_engagement_rate': round(float(data_copy['engagement_rate'].mean()), 2),
            'highly_viral_posts': len(highly_viral),
            'viral_posts': len(viral),
            'normal_posts': len(normal),
            'viral_percentage': round(len(viral) / len(data) * 100, 1),
            'highly_viral_percentage': round(len(highly_viral) / len(data) * 100, 1)
        }
        
        viral_total = len(viral) + len(highly_viral)
        results['content_insights'].append(f"Viral Performance: {viral_total}/{len(data)} posts achieved viral status (5%+ engagement rate)")
        
        if len(highly_viral) > 0:
            avg_viral_engagement = highly_viral['Engagements'].mean()
            results['content_insights'].append(f"Highly Viral Content: {len(highly_viral)} posts, {avg_viral_engagement:.0f} avg engagement")
            
            # Analyze viral content characteristics
            viral_content_types = highly_viral['Content Type'].value_counts().to_dict()
            results['viral_analysis']['viral_content_types'] = viral_content_types
            results['recommendations'].append(f"Scale viral content format: {list(viral_content_types.keys())[0] if viral_content_types else 'Video'}")
    
    # ALGORITHM PERFORMANCE ANALYSIS (For You Page)
    if 'For You Video Views' in data.columns:
        fyp_views = data['For You Video Views'].sum()
        total_views = data['Video Views'].sum()
        
        if total_views > 0:
            fyp_percentage = (fyp_views / total_views) * 100
            
            results['algorithm_performance'] = {
                'fyp_views': int(fyp_views),
                'fyp_percentage': round(fyp_percentage, 1),
                'algorithm_status': 'Excellent' if fyp_percentage > 90 else 'Good' if fyp_percentage > 70 else 'Needs Improvement'
            }
            
            results['content_insights'].append(f"For You Page Algorithm: {fyp_percentage:.1f}% of views from FYP ({results['algorithm_performance']['algorithm_status']} algorithm performance)")
            
            if fyp_percentage > 90:
                results['recommendations'].append("Maintain current content strategy - excellent algorithm performance")
            elif fyp_percentage < 70:
                results['recommendations'].append("Optimize content for TikTok algorithm - low FYP penetration")
    
    # HASHTAG STRATEGY ANALYSIS
    posts_with_content = data[data['Post'].notna()]
    if len(posts_with_content) > 0:
        # Extract all hashtags with performance
        hashtag_performance = []
        for _, row in posts_with_content.iterrows():
            hashtags = extract_hashtags(row['Post'])
            for hashtag in hashtags:
                hashtag_performance.append({
                    'hashtag': hashtag,
                    'engagement': row['Engagements'],
                    'views': row['Video Views'] if 'Video Views' in row else 0
                })
        
        if hashtag_performance:
            hashtag_df = pd.DataFrame(hashtag_performance)
            hashtag_summary = hashtag_df.groupby('hashtag').agg({
                'engagement': ['count', 'mean'],
                'views': 'mean'
            }).round(0)
            
            # Top performing hashtags
            top_hashtags = hashtag_summary.sort_values(('engagement', 'mean'), ascending=False).head(5)
            
            hashtag_strategy = {
                'total_hashtags_used': len(hashtag_summary),
                'avg_hashtags_per_post': round(len(hashtag_performance) / len(posts_with_content), 1),
                'top_hashtags': {}
            }
            
            for hashtag, metrics in top_hashtags.iterrows():
                hashtag_strategy['top_hashtags'][hashtag] = {
                    'uses': int(metrics[('engagement', 'count')]),
                    'avg_engagement': float(metrics[('engagement', 'mean')]),
                    'avg_views': float(metrics[('views', 'mean')])
                }
            
            results['hashtag_strategy'] = hashtag_strategy
            
            # Hashtag insights
            if top_hashtags.empty == False:
                best_hashtag = top_hashtags.index[0]
                best_performance = top_hashtags.iloc[0][('engagement', 'mean')]
                results['content_insights'].append(f"Top Hashtag: {best_hashtag} ({best_performance:.0f} avg engagement)")
                
                # Check for trending topics
                trending_indicators = ['#Gaza', '#Palestine', '#Israel', '#Trump', '#China', '#Climate']
                used_trending = [tag for tag in hashtag_strategy['top_hashtags'].keys() if any(trend.lower() in tag.lower() for trend in trending_indicators)]
                
                if used_trending:
                    results['content_insights'].append(f"Trending Topic Success: {', '.join(used_trending)} performing well")
                    results['recommendations'].append("Continue trending topic integration - proven viral strategy")
    
    # ENGAGEMENT COMPOSITION ANALYSIS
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
            
            results['viral_analysis']['engagement_composition'] = engagement_composition
            results['content_insights'].append(f"Engagement Pattern: {engagement_composition['likes_percentage']}% likes, {engagement_composition['comments_percentage']}% comments, {engagement_composition['shares_percentage']}% shares")
            
            # High comment rate indicates political discussion
            if engagement_composition['comments_percentage'] > 10:
                results['recommendations'].append("Content sparking political discussions - continue current event focus")
    
    # TIMING OPTIMIZATION FOR TIKTOK
    if 'Date' in data.columns and len(data) > 3:
        data_copy = data.copy()
        data_copy['hour'] = data_copy['Date'].dt.hour
        
        hourly_performance = data_copy.groupby('hour')['Engagements'].agg(['count', 'mean']).round(1)
        hourly_performance = hourly_performance[hourly_performance['count'] >= 1]
        best_hours = hourly_performance.sort_values('mean', ascending=False).head(3)
        
        timing_analysis = {
            'best_hours': {f"{int(hour):02d}:00": float(row['mean']) for hour, row in best_hours.iterrows()},
            'posting_pattern': hourly_performance['count'].to_dict()
        }
        
        results['algorithm_performance']['timing_optimization'] = timing_analysis
        
        if len(best_hours) > 0:
            top_hour = best_hours.index[0]
            top_engagement = best_hours.iloc[0]['mean']
            results['content_insights'].append(f"Peak Algorithm Hour: {top_hour:02d}:00 ({top_engagement:.0f} avg engagement)")
            
            # Special insight for early morning (algorithm optimization)
            if top_hour <= 7:
                results['recommendations'].append("Early morning posting strategy successful - continue for algorithm optimization")
    
    return results

def generate_tiktok_insights(analysis_data: Dict) -> str:
    """Generate readable TikTok viral insights."""
    
    insights = []
    
    # Viral performance summary
    if 'viral_analysis' in analysis_data:
        va = analysis_data['viral_analysis']
        insights.append(f"Viral Content Analysis:")
        insights.append(f"  Total Views: {va['total_views']:,}")
        insights.append(f"  Viral Posts: {va.get('viral_posts', 0)} ({va.get('viral_percentage', 0):.1f}%)")
        insights.append(f"  Highly Viral Posts: {va.get('highly_viral_posts', 0)} ({va.get('highly_viral_percentage', 0):.1f}%)")
        insights.append(f"  Avg Engagement Rate: {va['avg_engagement_rate']:.2f}%")
    
    # Algorithm performance
    if 'algorithm_performance' in analysis_data:
        ap = analysis_data['algorithm_performance']
        
        if 'fyp_views' in ap:
            insights.append(f"Algorithm Performance:")
            insights.append(f"  For You Page: {ap['fyp_percentage']:.1f}% of views ({ap['algorithm_status']})")
        
        if 'timing_optimization' in ap:
            timing = ap['timing_optimization']
            best_times = list(timing['best_hours'].keys())[:2]
            insights.append(f"  Optimal Timing: {', '.join(best_times)} for peak engagement")
    
    # Hashtag strategy
    if 'hashtag_strategy' in analysis_data:
        hs = analysis_data['hashtag_strategy']
        insights.append(f"Hashtag Strategy:")
        insights.append(f"  Total Hashtags: {hs['total_hashtags_used']} unique tags used")
        insights.append(f"  Avg per Post: {hs['avg_hashtags_per_post']:.1f}")
        
        if 'top_hashtags' in hs:
            top_tags = list(hs['top_hashtags'].keys())[:3]
            insights.append(f"  Top Performers: {', '.join(top_tags)}")
    
    # Strategic recommendations
    if 'recommendations' in analysis_data and analysis_data['recommendations']:
        insights.append(f"Strategic Recommendations:")
        for rec in analysis_data['recommendations']:
            insights.append(f"  • {rec}")
    
    return '\n'.join(insights)
