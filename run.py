from app import create_app
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)
logger.info("=" * 60)
logger.info("STARTING FLASK APPLICATION")
logger.info("=" * 60)

# Create Flask app using factory
app = create_app()

# IMPORTANT:
# Do NOT use app.run() on Render.
# Gunicorn will start the app for production.
# So we remove the if __name__ == "__main__" block completely.
