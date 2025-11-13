"""
Test script to verify predictions work correctly
"""
import logging
import sys
import os

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

logger.info("=" * 60)
logger.info("PREDICTION TEST SCRIPT")
logger.info("=" * 60)

try:
    # Import the model
    from app.model import predict_shark
    
    # Test cases
    test_cases = [
        {
            "name": "Test 1: Low values",
            "ocean_heat_content": -200000000,
            "sea_level": 4,
            "ocean_ph": 8
        },
        {
            "name": "Test 2: High values",
            "ocean_heat_content": 200000000,
            "sea_level": 11,
            "ocean_ph": 8
        },
        {
            "name": "Test 3: Medium values",
            "ocean_heat_content": 0,
            "sea_level": 7,
            "ocean_ph": 8
        }
    ]
    
    logger.info(f"\nRunning {len(test_cases)} prediction tests...\n")
    
    for i, test in enumerate(test_cases, 1):
        logger.info(f"\n{test['name']}")
        logger.info("-" * 40)
        
        ocean_heat = test['ocean_heat_content']
        sea_level = test['sea_level']
        ocean_ph = test['ocean_ph']
        
        logger.info(f"Inputs:")
        logger.info(f"  - Ocean Heat Content: {ocean_heat}")
        logger.info(f"  - Sea Level: {sea_level}")
        logger.info(f"  - Ocean pH: {ocean_ph}")
        
        prediction = predict_shark(ocean_heat, sea_level, ocean_ph)
        
        logger.info(f"Output:")
        logger.info(f"  - Predicted Shark Probability: {prediction:.4f}")
        logger.info(f"  - Within 0-1 range: {'YES' if 0 <= prediction <= 1 else 'NO'}")
    
    logger.info("\n" + "=" * 60)
    logger.info("ALL TESTS COMPLETED SUCCESSFULLY")
    logger.info("=" * 60)
    
except Exception as e:
    logger.error(f"ERROR: {str(e)}", exc_info=True)
    print(f"\nFAILED: {str(e)}")
    sys.exit(1)
