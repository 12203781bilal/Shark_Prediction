from flask import Blueprint, render_template
import pandas as pd
import logging

logger = logging.getLogger(__name__)

map_bp = Blueprint("map_page", __name__)

@map_bp.route("/map")
def map_view():
    logger.info("Map view requested")
    try:
        logger.info("Loading shark data from: data/1754633975.csv")
        df = pd.read_csv("data/1754633975.csv", skiprows=14)  # Skip header rows
        
        logger.info(f"Data loaded. Shape: {df.shape}")
        logger.info(f"Columns: {df.columns.tolist()}")
        
        # convert to dict for templating
        points = df.to_dict(orient="records")
        logger.info(f"Converted {len(points)} points to records")

        return render_template("map.html", points=points)
    
    except Exception as e:
        logger.error(f"Error loading map data: {str(e)}", exc_info=True)
        return render_template("map.html", points=[])  # Return empty map on error
