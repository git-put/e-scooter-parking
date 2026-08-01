import logging
import json
import sys
from datetime import datetime, UTC
from secrets import token_hex
from zoneinfo import ZoneInfo


class JsonFormatter(logging.Formatter):
    """
    Converts log records into JSON format.
    Designed for cloud logging systems like Google Cloud Logging.
    """

    def __init__(self, execution_id):
        super().__init__()
        self.execution_id = execution_id

    def format(self, record):

        timestamp_utc = datetime.now(UTC)
        timestamp_local = datetime.now(ZoneInfo("Europe/Berlin"))

        log_entry = {
            "logger": record.name,
            "execution_id": self.execution_id,
            "message": record.getMessage(), 
            "severity_level": record.levelname,
            "timestamp_utc": timestamp_utc.isoformat().replace("+00:00", "Z"),
            "timestamp_local": timestamp_local.isoformat(),
            "local_timezone": "Europe/Berlin",
        }

        return json.dumps(log_entry)


def get_logger(pipeline_name: str):
    """
    Creates and returns a structured JSON logger for a specific pipeline.
    """

    # Unique identifier for this container execution
    execution_id = token_hex(4)

    logger = logging.getLogger(pipeline_name)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers in notebooks or repeated imports
    if logger.hasHandlers():
        logger.handlers.clear()

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(JsonFormatter(execution_id))

    logger.addHandler(console_handler)

    logger.info(f"Logger initialized for pipeline: {pipeline_name}")

    return logger, execution_id
