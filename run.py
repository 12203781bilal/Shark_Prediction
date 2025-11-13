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

app = create_app()

if __name__ == "__main__":
    logger.info("Running Flask app on http://localhost:5000")
    app.run(debug=True)
