from flask import Blueprint, render_template, jsonify, send_from_directory, abort
import pandas as pd
import json
import logging

logger = logging.getLogger(__name__)

analytics_bp = Blueprint("analytics_page", __name__)

@analytics_bp.route("/analytics")
def analytics_view():
    """Display analytics dashboard with timeline and statistics"""
    logger.info("Analytics view requested")
    try:
        logger.info("Loading data for analytics...")
        
        # Load training data
        df = pd.read_csv("data/ocean_data_cleaned_and_merged.csv")
        logger.info(f"Data loaded. Shape: {df.shape}")
        
        # Convert date column to datetime
        df['date'] = pd.to_datetime(df['date'])
        
        # Create timeline data
        timeline_data = {
            'dates': df['date'].dt.strftime('%Y-%m-%d').tolist(),
            'ocean_heat': df['ocean_heat_content'].tolist(),
            'sea_level': df['sea_level'].tolist(),
            'ocean_ph': df['ocean_ph'].tolist()
        }
        
        # Calculate statistics
        stats = {
            'ocean_heat': {
                'min': float(df['ocean_heat_content'].min()),
                'max': float(df['ocean_heat_content'].max()),
                'mean': float(df['ocean_heat_content'].mean()),
                'std': float(df['ocean_heat_content'].std())
            },
            'sea_level': {
                'min': float(df['sea_level'].min()),
                'max': float(df['sea_level'].max()),
                'mean': float(df['sea_level'].mean()),
                'std': float(df['sea_level'].std())
            },
            'ocean_ph': {
                'min': float(df['ocean_ph'].min()),
                'max': float(df['ocean_ph'].max()),
                'mean': float(df['ocean_ph'].mean()),
                'std': float(df['ocean_ph'].std())
            }
        }
        
        logger.info("Analytics data prepared successfully")
        return render_template(
            "analytics.html",
            timeline_data=json.dumps(timeline_data),
            stats=json.dumps(stats)
        )
    
    except Exception as e:
        logger.error(f"Error loading analytics data: {str(e)}", exc_info=True)
        return render_template("analytics.html", timeline_data=json.dumps({}), stats=json.dumps({}))

@analytics_bp.route("/api/timeline-data")
def get_timeline_data():
    """API endpoint for timeline data"""
    try:
        df = pd.read_csv("data/ocean_data_cleaned_and_merged.csv")
        df['date'] = pd.to_datetime(df['date'])
        
        return jsonify({
            'status': 'success',
            'dates': df['date'].dt.strftime('%Y-%m-%d').tolist(),
            'ocean_heat': df['ocean_heat_content'].tolist(),
            'sea_level': df['sea_level'].tolist(),
            'ocean_ph': df['ocean_ph'].tolist()
        })
    except Exception as e:
        logger.error(f"Error fetching timeline data: {str(e)}")
        return jsonify({'status': 'error', 'message': str(e)}), 500


@analytics_bp.route('/analytics/video')
def analytics_video():
    """Serve the analytics MP4 video from data/video directory."""
    try:
        video_dir = 'data/video'
        filename = 'ydTFd-KcxKCCFLII.mp4'
        # Ensure the file exists and serve it
        return send_from_directory(video_dir, filename, as_attachment=False)
    except Exception as e:
        logger.error(f"Error serving analytics video: {str(e)}")
        abort(404)
