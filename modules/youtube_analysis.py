#!/usr/bin/env python3
"""
YouTube Comprehensive Analysis Module
Video platform performance and educational content analysis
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

def analyze_youtube_comprehensive(data: pd.DataFrame) -> Dict:
    """
    Comprehensive YouTube analysis including:
    - Video retention and watch time analysis
    - Subscriber growth metrics
    - Educational content performance
    - Algorithm optimization insights
    """
    
    if len(data) == 0:
        return {
            'summary': {'videos': 0, 'total_engagement': 0, 'avg_engagement': 0},
            'insights': [],
            'recommendations': []
        }
    
    # Clean data
    data = data.copy()
    for col in ['Engagements', 'Video Views', 'Estimated Minutes Watched', 'Likes', 'Comments', 'Shares', 'Subscribers Gained from Video']:
        if col in data.columns:
            data[col] = data[col].apply(clean_numeric)
    
    results = {
        'summary': {
            'total_videos': len(data),
            'total_engagement': int(data['Engagements'].sum()),
            'avg_engagement': round(float(data['Engagements'].mean()), 1)
        },
        'video_performance': {},
        'audience_growth': {},
        'content_quality': {},
        'strategic_insights': [],
        'recommendations': []
    }
    
    # VIDEO PERFORMANCE ANALYSIS
    if 'Video Views' in data.columns:
        total_views = data['Video Views'].sum()
        avg_views = data['Video Views'].mean()
        
        results['video_performance'] = {
            'total_views': int(total_views),
            'avg_views_per_video': round(float(avg_views), 0)
        }
        
        # Engagement rate per view
        if total_views > 0:
            engagement_rate = (data['Engagements'].sum() / total_views) * 100
            results['video_performance']['engagement_rate_per_view'] = round(engagement_rate, 2)
            results['strategic_insights'].append(f"Video Engagement Rate: {engagement_rate:.2f}% per view")
    
    # WATCH TIME ANALYSIS (Key YouTube metric)
    if 'Estimated Minutes Watched' in data.columns:
        total_watch_time = data['Estimated Minutes Watched'].sum()
        avg_watch_time = data['Estimated Minutes Watched'].mean()
        
        results['video_performance']['watch_time'] = {
            'total_minutes': float(total_watch_time),
            'total_hours': round(float(total_watch_time / 60), 1),
            'avg_minutes_per_video': round(float(avg_watch_time), 1)
        }
        
        # Average retention per view
        if 'Video Views' in data.columns and data['Video Views'].sum() > 0:
            avg_retention_seconds = (total_watch_time * 60) / data['Video Views'].sum()
            results['video_performance']['avg_retention_seconds'] = round(float(avg_retention_seconds), 1)
            results['strategic_insights'].append(f"Average Retention: {avg_retention_seconds:.1f} seconds per view (algorithm-important metric)")
            
            if avg_retention_seconds > 180:  # 3+ minutes
                results['recommendations'].append("Excellent retention - continue long-form educational content strategy")
            elif avg_retention_seconds < 120:  # <2 minutes
                results['recommendations'].append("Improve retention - optimize video length and content quality")
    
    # SUBSCRIBER GROWTH ANALYSIS
    if 'Subscribers Gained from Video' in data.columns:
        total_subs_gained = data['Subscribers Gained from Video'].sum()
        avg_subs_per_video = data['Subscribers Gained from Video'].mean()
        videos_gaining_subs = (data['Subscribers Gained from Video'] > 0).sum()
        
        results['audience_growth'] = {
            'total_subscribers_gained': int(total_subs_gained),
            'avg_subscribers_per_video': round(float(avg_subs_per_video), 1),
            'videos_gaining_subscribers': int(videos_gaining_subs),
            'subscriber_conversion_rate': round(videos_gaining_subs / len(data) * 100, 1)
        }
        
        results['strategic_insights'].append(f"Subscriber Growth: {total_subs_gained:.0f} new subscribers, {subscriber_conversion_rate:.1f}% of videos convert viewers")
        
        # Subscriber conversion efficiency
        if 'Video Views' in data.columns and data['Video Views'].sum() > 0:
            conversion_rate = (total_subs_gained / data['Video Views'].sum()) * 100
            results['audience_growth']['subscriber_conversion_per_view'] = round(conversion_rate, 4)
            results['strategic_insights'].append(f"Subscriber Conversion Rate: {conversion_rate:.4f}% of viewers become subscribers")
    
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
            
            results['content_quality']['engagement_composition'] = engagement_composition
            results['strategic_insights'].append(f"Engagement Pattern: {engagement_composition['likes_percentage']}% likes, {engagement_composition['comments_percentage']}% comments, {engagement_composition['shares_percentage']}% shares")
            
            # Educational content indicators
            if engagement_composition['shares_percentage'] > 15:
                results['recommendations'].append("High share rate indicates valuable educational content - continue current strategy")
            
            if engagement_composition['comments_percentage'] > 5:
                results['recommendations'].append("Strong discussion generation - content creating meaningful conversations")
    
    # CONTENT VALUE INDICATORS
    if 'Video Added to Playlists' in data.columns:
        playlist_adds = data['Video Added to Playlists'].sum()
        playlist_removes = data['Video Removed from Playlists'].sum() if 'Video Removed from Playlists' in data.columns else 0
        net_playlist_value = playlist_adds - playlist_removes
        
        results['content_quality']['playlist_performance'] = {
            'videos_added_to_playlists': int(playlist_adds),
            'videos_removed_from_playlists': int(playlist_removes),
            'net_playlist_value': int(net_playlist_value)
        }
        
        if net_playlist_value > 0:
            results['strategic_insights'].append(f"Content Value: {net_playlist_value:.0f} net playlist additions (reference quality content)")
    
    # VIDEO QUALITY TIER ANALYSIS
    if len(data) > 3:
        # High-quality videos (top 25%)
        q75 = data['Engagements'].quantile(0.75)
        high_quality_videos = data[data['Engagements'] >= q75]
        
        if len(high_quality_videos) > 0:
            results['content_quality']['high_quality_videos'] = {
                'count': len(high_quality_videos),
                'avg_engagement': round(float(high_quality_videos['Engagements'].mean()), 1),
                'avg_views': round(float(high_quality_videos['Video Views'].mean()), 0) if 'Video Views' in high_quality_videos.columns else 0
            }
            
            # Analyze characteristics of high-quality videos
            if 'Estimated Minutes Watched' in high_quality_videos.columns and 'Video Views' in high_quality_videos.columns:
                hq_retention = (high_quality_videos['Estimated Minutes Watched'].sum() * 60) / high_quality_videos['Video Views'].sum()
                results['strategic_insights'].append(f"High-Quality Video Retention: {hq_retention:.1f} seconds avg (top 25% content)")
    
    return results

def generate_youtube_insights(analysis_data: Dict) -> str:
    """Generate readable YouTube insights."""
    
    insights = []
    
    # Video performance summary
    if 'video_performance' in analysis_data:
        vp = analysis_data['video_performance']
        insights.append(f"Video Performance:")
        insights.append(f"  Total Views: {vp['total_views']:,}")
        insights.append(f"  Avg Views per Video: {vp['avg_views_per_video']:,.0f}")
        
        if 'engagement_rate_per_view' in vp:
            insights.append(f"  Engagement Rate: {vp['engagement_rate_per_view']:.2f}% per view")
        
        if 'watch_time' in vp:
            wt = vp['watch_time']
            insights.append(f"  Total Watch Time: {wt['total_hours']:.1f} hours")
            
            if 'avg_retention_seconds' in vp:
                insights.append(f"  Avg Retention: {vp['avg_retention_seconds']:.1f} seconds per view")
    
    # Audience growth
    if 'audience_growth' in analysis_data:
        ag = analysis_data['audience_growth']
        insights.append(f"Audience Growth:")
        insights.append(f"  Subscribers Gained: {ag['total_subscribers_gained']}")
        insights.append(f"  Conversion Rate: {ag.get('subscriber_conversion_per_view', 0):.4f}% of viewers subscribe")
    
    # Content quality indicators
    if 'content_quality' in analysis_data:
        cq = analysis_data['content_quality']
        
        if 'playlist_performance' in cq:
            pp = cq['playlist_performance']
            insights.append(f"Content Value: {pp['net_playlist_value']:+} net playlist additions")
        
        if 'engagement_composition' in cq:
            ec = cq['engagement_composition']
            insights.append(f"Engagement Mix: {ec['shares_percentage']:.1f}% shares (educational value indicator)")
    
    # Strategic recommendations
    if 'recommendations' in analysis_data and analysis_data['recommendations']:
        insights.append(f"Strategic Recommendations:")
        for rec in analysis_data['recommendations']:
            insights.append(f"  • {rec}")
    
    return '\n'.join(insights)
