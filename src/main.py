from pipeline_logger import get_logger
from setup_database import setup_db

# Global logger created once per container
logger, execution_id = get_logger("e-scooter-parking")

def scooter_pipeline():

    logger.info("Pipeline started")

    # Your pipeline logic goes here
    setup_db(logger)
    # extract_data()
    # transform_data()
    # load_data()

    logger.info("Pipeline finished successfully")

    return "Pipeline completed"

scooter_pipeline()
