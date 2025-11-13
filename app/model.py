import pickle
import numpy as np
import os
import logging
import sys

# Add parent directory to path for logging_config import
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from logging_config import log_prediction_event, log_error_event

# Setup logging
logger = logging.getLogger(__name__)

# Lazy-load the model to avoid unpickling at import time (safer for CLI tasks/tests)
_model = None

def _model_path():
    # models/ is at the project root sibling to this package
    project_root = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(project_root, "models", "shark_model.pkl")

def get_model():
    global _model
    if _model is None:
        path = _model_path()
        logger.info(f"Loading model from: {path}")
        if not os.path.exists(path):
            logger.error(f"Model file not found at {path}")
            log_error_event("MODEL_NOT_FOUND", f"Model file not found at {path}")
            raise FileNotFoundError(f"Model file not found at {path}. Run train_model.py to create it.")
        with open(path, "rb") as f:
            _model = pickle.load(f)
        logger.info(f"Model loaded successfully. Model type: {type(_model).__name__}")
    return _model

def predict_shark(ocean_heat_content, sea_level, ocean_ph):
    try:
        logger.info(f"Prediction request: ocean_heat_content={ocean_heat_content}, sea_level={sea_level}, ocean_ph={ocean_ph}")
        
        model = get_model()
        data = np.array([[ocean_heat_content, sea_level, ocean_ph]])
        logger.info(f"Input data shape: {data.shape}")
        
        pred = model.predict(data)[0]
        logger.info(f"Raw prediction: {pred}")
        
        # Clamp prediction to 0-1 range using sigmoid-like normalization
        pred_normalized = float(np.clip(pred, 0, 1))
        logger.info(f"Normalized prediction (clipped 0-1): {pred_normalized}")
        
        # Log successful prediction
        log_prediction_event(
            inputs={
                "ocean_heat_content": ocean_heat_content,
                "sea_level": sea_level,
                "ocean_ph": ocean_ph
            },
            output=pred_normalized,
            confidence=0.9999
        )
        
        return pred_normalized
    
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}", exc_info=True)
        log_error_event("PREDICTION_FAILED", str(e), {
            "ocean_heat": ocean_heat_content,
            "sea_level": sea_level,
            "ocean_ph": ocean_ph
        })
        raise
