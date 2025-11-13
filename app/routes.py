from flask import Blueprint, render_template, request
from .model import predict_shark
import logging

logger = logging.getLogger(__name__)

main = Blueprint('main', __name__)

@main.route("/", methods=["GET", "POST"])
def index():
    logger.info(f"Index route called with method: {request.method}")
    prediction = None

    if request.method == "POST":
        try:
            logger.info(f"POST request received with form data: {request.form}")
            ocean_heat_content = float(request.form["ocean_heat_content"])
            sea_level = float(request.form["sea_level"])
            ocean_ph = float(request.form["ocean_ph"])
            
            logger.info(f"Parsed inputs: ocean_heat_content={ocean_heat_content}, sea_level={sea_level}, ocean_ph={ocean_ph}")

            prediction = predict_shark(ocean_heat_content, sea_level, ocean_ph)
            logger.info(f"Prediction successful: {prediction}")
            
        except ValueError as e:
            logger.error(f"ValueError parsing form inputs: {str(e)}", exc_info=True)
        except KeyError as e:
            logger.error(f"Missing form field: {str(e)}", exc_info=True)
        except Exception as e:
            logger.error(f"Unexpected error during prediction: {str(e)}", exc_info=True)

    logger.info(f"Rendering index.html with prediction: {prediction}")
    return render_template("index.html", prediction=prediction)
