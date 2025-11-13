from flask import Flask
import logging

def create_app():
    app = Flask(__name__)
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    logger = logging.getLogger(__name__)
    logger.info("Creating Flask app...")

    from .routes import main
    app.register_blueprint(main)

    from .routes_map import map_bp
    app.register_blueprint(map_bp)

    # Analytics blueprint
    try:
        from .routes_analytics import analytics_bp
        app.register_blueprint(analytics_bp)
        logger.info("Analytics route registered")
    except Exception as e:
        logger.warning(f"Could not register analytics route: {str(e)}")

    # Time map blueprint - commented out for now
    try:
        from .routes_timemap import time_bp
        app.register_blueprint(time_bp)
        logger.info("Time map route registered")
    except Exception as e:
        logger.warning(f"Could not register time map route: {str(e)}")
    
    logger.info("Flask app created successfully")
    return app
