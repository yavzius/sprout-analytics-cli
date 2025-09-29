#!/usr/bin/env python3
"""
LinkedIn Comprehensive Analysis Module
Professional platform analysis with business impact metrics
"""

import pandas as pd
import numpy as np
from typing import Dict

def clean_numeric(value):
    if pd.isna(value):
        return 0
    if isinstance(value, str):
        return pd.to_numeric(value.replace(',', ''), errors='coerce')
    return pd.to_numeric(value, errors='coerce')

def analyze_linkedin_comprehensive(data: pd.DataFrame) -> Dict:
    """
    Comprehensive LinkedIn analysis including:
    - Document format innovation analysis
    - Professional engagement metrics
    - Content length optimization
    - Business day performance patterns
    - Traffic generation analysis
    """
    
    if len(data) == 0:
        return {
            'summary': {'posts': 0, 'total_engagement': 0, 'avg_engagement': 0},
            'insights': [],
            'recommendations': []
        }
    
    # Clean data
    data = data.copy()
    for col in ['Engagements', 'Impressions', 'Post Link Clicks', 'Likes', 'Comments', 'Shares']:
        if col in data.columns:
            data[col] = data[col].apply(clean_numeric)
    
    results = {
        'summary': {
            'total_posts': len(data),
            'total_engagement': int(data['Engagements'].sum()),
            'avg_engagement': round(float(data['Engagements'].mean()), 1),
            'total_impressions': int(data['Impressions'].sum()) if 'Impressions' in data.columns else 0
        },
        'professional_metrics': {},
        'content_strategy': {},
        'business_impact': {},
        'optimization_insights': [],
        'recommendations': []
    }
    
    # PROFESSIONAL ENGAGEMENT METRICS
    if all(col in data.columns for col in ['Comments', 'Shares', 'Engagements']):
        total_comments = data['Comments'].sum()
        total_shares = data['Shares'].sum()
        total_engagement = data['Engagements'].sum()
        
        if total_engagement > 0:
            results['professional_metrics'] = {
                'comment_rate': round(total_comments / total_engagement * 100, 2),
                'share_rate': round(total_shares / total_engagement * 100, 2),
                'discussion_posts': int((data['Comments'] > 0).sum()),
                'amplification_posts': int((data['Shares'] > 0).sum())
            }
            
            results['optimization_insights'].append(f"Professional Discussion: {total_comments / total_engagement * 100:.1f}% comment rate (higher = more professional discussion)")
            results['optimization_insights'].append(f"Content Amplification: {total_shares / total_engagement * 100:.1f}% share rate (higher = more professional sharing)")
    
    # BUSINESS IMPACT METRICS (Traffic Generation)
    if 'Post Link Clicks' in data.columns:
        total_clicks = data['Post Link Clicks'].sum()
        avg_clicks = data['Post Link Clicks'].mean()
        posts_with_clicks = (data['Post Link Clicks'] > 0).sum()
        
        results['business_impact'] = {
            'total_clicks': int(total_clicks),
            'avg_clicks_per_post': round(float(avg_clicks), 1),
            'posts_generating_traffic': int(posts_with_clicks),
            'traffic_conversion_rate': round(posts_with_clicks / len(data) * 100, 1)
        }
        
        results['optimization_insights'].append(f"Traffic Generation: {total_clicks:,} total clicks, {avg_clicks:.0f} avg per post")
        
        # Click-through rate analysis
        if 'Impressions' in data.columns and data['Impressions'].sum() > 0:
            ctr = total_clicks / data['Impressions'].sum() * 100
            results['business_impact']['click_through_rate'] = round(ctr, 2)
            results['optimization_insights'].append(f"Click-Through Rate: {ctr:.2f}% (excellent professional engagement)")
    
    # DOCUMENT FORMAT ANALYSIS (LinkedIn Innovation)
    content_type_performance = {}
    for content_type in data['Content Type'].unique():
        if pd.notna(content_type):
            ct_data = data[data['Content Type'] == content_type]
            
            performance = {
                'count': len(ct_data),
                'avg_engagement': round(float(ct_data['Engagements'].mean()), 1),
                'total_engagement': int(ct_data['Engagements'].sum()),
                'avg_clicks': round(float(ct_data['Post Link Clicks'].mean()), 1) if 'Post Link Clicks' in ct_data.columns else 0
            }
            
            content_type_performance[content_type] = performance
    
    results['content_strategy']['content_type_performance'] = content_type_performance
    
    # Highlight Document format success
    if 'Document' in content_type_performance:
        doc_performance = content_type_performance['Document']
        results['optimization_insights'].append(f"Document Format Innovation: {doc_performance['count']} posts, {doc_performance['avg_engagement']:.0f} avg engagement, {doc_performance['avg_clicks']:.0f} avg clicks")
        
        if doc_performance['avg_engagement'] > data['Engagements'].mean():
            results['recommendations'].append("Scale Document format - outperforming other content types")
    
    # CONTENT LENGTH OPTIMIZATION
    posts_with_content = data[data['Post'].notna() & (data['Post'].astype(str).str.strip() != '')]
    if len(posts_with_content) > 5:
        posts_with_content['word_count'] = posts_with_content['Post'].str.split().str.len()
        
        # Content length buckets
        short_posts = posts_with_content[posts_with_content['word_count'] <= 25]
        medium_posts = posts_with_content[(posts_with_content['word_count'] > 25) & (posts_with_content['word_count'] <= 75)]
        long_posts = posts_with_content[(posts_with_content['word_count'] > 75) & (posts_with_content['word_count'] <= 150)]
        very_long_posts = posts_with_content[posts_with_content['word_count'] > 150]
        
        length_analysis = {}
        for length_name, length_data in [('Short (1-25)', short_posts), ('Medium (26-75)', medium_posts), 
                                        ('Long (76-150)', long_posts), ('Very Long (150+)', very_long_posts)]:
            if len(length_data) > 0:
                length_analysis[length_name] = {
                    'count': len(length_data),
                    'avg_engagement': round(float(length_data['Engagements'].mean()), 1)
                }
        
        results['content_strategy']['length_optimization'] = length_analysis
        
        # Find optimal length
        if length_analysis:
            best_length = max(length_analysis.items(), key=lambda x: x[1]['avg_engagement'])
            results['optimization_insights'].append(f"Optimal Content Length: {best_length[0]} ({best_length[1]['avg_engagement']:.0f} avg engagement)")
            
            if 'Long (76-150)' in length_analysis and length_analysis['Long (76-150)']['avg_engagement'] > data['Engagements'].mean() * 1.5:
                results['recommendations'].append("Optimize for 76-150 word content length (professional sweet spot identified)")
    
    # BUSINESS DAY OPTIMIZATION
    if 'Date' in data.columns:
        data_copy = data.copy()
        data_copy['day_of_week'] = data_copy['Date'].dt.day_name()
        
        business_days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
        weekday_data = data_copy[data_copy['day_of_week'].isin(business_days)]
        weekend_data = data_copy[~data_copy['day_of_week'].isin(business_days)]
        
        daily_performance = data_copy.groupby('day_of_week')['Engagements'].mean().round(1)
        
        results['professional_metrics']['business_day_optimization'] = {
            'weekday_avg': round(float(weekday_data['Engagements'].mean()), 1) if len(weekday_data) > 0 else 0,
            'weekend_avg': round(float(weekend_data['Engagements'].mean()), 1) if len(weekend_data) > 0 else 0,
            'daily_breakdown': daily_performance.to_dict(),
            'best_business_days': daily_performance.reindex(business_days).nlargest(3).to_dict()
        }
        
        best_days = daily_performance.nlargest(2)
        results['optimization_insights'].append(f"Best Professional Days: {', '.join(best_days.index)} ({best_days.values[0]:.0f} avg engagement)")
    
    return results

def generate_linkedin_insights(analysis_data: Dict) -> str:
    """Generate readable LinkedIn professional insights."""
    
    insights = []
    
    # Professional metrics summary
    if 'professional_metrics' in analysis_data:
        pm = analysis_data['professional_metrics']
        insights.append(f"Professional Engagement Analysis:")
        
        if 'comment_rate' in pm:
            insights.append(f"  Discussion Quality: {pm['comment_rate']:.1f}% comment rate")
        if 'share_rate' in pm:
            insights.append(f"  Amplification Quality: {pm['share_rate']:.1f}% share rate")
        
        if 'business_day_optimization' in pm:
            bdo = pm['business_day_optimization']
            insights.append(f"  Business Day Optimization: {bdo['weekday_avg']:.0f} avg (weekdays) vs {bdo['weekend_avg']:.0f} avg (weekends)")
    
    # Business impact
    if 'business_impact' in analysis_data:
        bi = analysis_data['business_impact']
        insights.append(f"Business Impact Metrics:")
        insights.append(f"  Website Traffic: {bi['total_clicks']:,} total clicks ({bi['avg_clicks_per_post']:.0f} avg per post)")
        insights.append(f"  Traffic Conversion: {bi['traffic_conversion_rate']:.1f}% of posts generate clicks")
        
        if 'click_through_rate' in bi:
            insights.append(f"  Professional CTR: {bi['click_through_rate']:.2f}%")
    
    # Content strategy
    if 'content_strategy' in analysis_data:
        cs = analysis_data['content_strategy']
        
        if 'content_type_performance' in cs:
            insights.append(f"Content Format Performance:")
            
            # Sort by engagement
            formats = sorted(cs['content_type_performance'].items(), key=lambda x: x[1]['avg_engagement'], reverse=True)
            for format_name, metrics in formats[:3]:
                insights.append(f"  {format_name}: {metrics['count']} posts, {metrics['avg_engagement']:.0f} avg engagement")
        
        if 'length_optimization' in cs:
            insights.append(f"Content Length Optimization:")
            lengths = cs['length_optimization']
            for length_range, metrics in lengths.items():
                insights.append(f"  {length_range}: {metrics['count']} posts, {metrics['avg_engagement']:.0f} avg engagement")
    
    # Strategic recommendations
    if 'recommendations' in analysis_data and analysis_data['recommendations']:
        insights.append(f"Strategic Recommendations:")
        for rec in analysis_data['recommendations']:
            insights.append(f"  • {rec}")
    
    return '\n'.join(insights)
