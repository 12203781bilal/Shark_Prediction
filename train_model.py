import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle
import os
import logging
from logging_config import log_training_event, log_error_event, log_activity, log_change

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

logger.info("=" * 60)
logger.info("STARTING MODEL TRAINING")
logger.info("=" * 60)

log_activity("Model Training Started", "RandomForestRegressor training initiated")

try:
    logger.info("Reading CSV file: data/ocean_data_cleaned_and_merged.csv")
    log_training_event("DATA_LOADING", {"file": "ocean_data_cleaned_and_merged.csv", "status": "started"})
    
    df = pd.read_csv("data/ocean_data_cleaned_and_merged.csv")
    logger.info(f"CSV loaded successfully. Shape: {df.shape}")
    logger.info(f"Columns: {df.columns.tolist()}")
    logger.info(f"First row: {df.iloc[0].to_dict()}")
    log_training_event("DATA_LOADING", {"status": "complete", "rows": df.shape[0], "columns": df.shape[1]})

    # create synthetic shark probability column
    logger.info("Creating Shark_Presence target column...")
    log_training_event("TARGET_CREATION", {"target": "Shark_Presence", "formula": "0.4*heat + 0.3*level + 0.3*ph"})
    
    df["Shark_Presence"] = (
        0.4 * df["ocean_heat_content"] +
        0.3 * df["sea_level"] +
        0.3 * df["ocean_ph"]
    )
    logger.info(f"Shark_Presence stats: min={df['Shark_Presence'].min():.4f}, max={df['Shark_Presence'].max():.4f}, mean={df['Shark_Presence'].mean():.4f}")
    log_training_event("TARGET_STATS", {
        "min": float(df['Shark_Presence'].min()),
        "max": float(df['Shark_Presence'].max()),
        "mean": float(df['Shark_Presence'].mean())
    })

    logger.info("Preparing features and target...")
    X = df[["ocean_heat_content", "sea_level", "ocean_ph"]]
    y = df["Shark_Presence"]
    logger.info(f"Features shape: {X.shape}, Target shape: {y.shape}")
    log_training_event("FEATURE_PREPARATION", {"features": 3, "samples": X.shape[0]})

    logger.info("Splitting data into train/test (80/20)...")
    log_training_event("DATA_SPLIT", {"train_ratio": 0.8, "test_ratio": 0.2})
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    logger.info(f"Train size: {X_train.shape[0]}, Test size: {X_test.shape[0]}")
    log_training_event("DATA_SPLIT", {"train_size": X_train.shape[0], "test_size": X_test.shape[0]})

    logger.info("Creating RandomForestRegressor (200 estimators)...")
    log_training_event("MODEL_CREATION", {"model_type": "RandomForestRegressor", "estimators": 200, "random_state": 42})
    
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    
    logger.info("Training model...")
    log_training_event("MODEL_TRAINING", {"status": "started"})
    
    model.fit(X_train, y_train)
    
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    logger.info(f"Training R^2 score: {train_score:.4f}")
    logger.info(f"Testing R^2 score: {test_score:.4f}")
    log_training_event("MODEL_TRAINING", {
        "status": "complete",
        "train_r2": float(train_score),
        "test_r2": float(test_score)
    })

    logger.info("Creating models directory...")
    os.makedirs("models", exist_ok=True)

    logger.info("Saving model to models/shark_model.pkl...")
    log_training_event("MODEL_SAVE", {"file": "shark_model.pkl", "status": "started"})
    
    with open("models/shark_model.pkl", "wb") as f:
        pickle.dump(model, f)

    logger.info("=" * 60)
    logger.info("MODEL TRAINING COMPLETED SUCCESSFULLY")
    logger.info("=" * 60)
    log_training_event("MODEL_SAVE", {"file": "shark_model.pkl", "status": "complete"})
    log_activity("Model Training Completed", f"R² Score: {test_score:.4f}")
    
    print("\nSUCCESS: Model trained and saved as models/shark_model.pkl")
    print(f"Training R² Score: {train_score:.4f}")
    print(f"Testing R² Score: {test_score:.4f}")
    
except Exception as e:
    logger.error(f"ERROR: {str(e)}", exc_info=True)
    log_error_event("TRAINING_FAILED", str(e), {"stage": "model_training"})
    print(f"\nERROR: {str(e)}")
    import traceback
    traceback.print_exc()
