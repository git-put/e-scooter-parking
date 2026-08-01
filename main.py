from pipeline_logger import get_logger

# Global logger created once per container
logger, execution_id = get_logger("e-scooter-parking")

def scooter_pipeline(request):

    logger.info("Pipeline started")

    # Your pipeline logic goes here
    # extract_data()
    # transform_data()
    # load_data()

    logger.info("Pipeline finished successfully")

    return "Pipeline completed"
