import logging
import sys
from app.config import PRODUCER_LOG_FILE, CONSUMER_LOG_FILE

def setup_logger(name, log_file, level=logging.INFO):
    """
    Sets up a logger that writes to both a file and the console (stdout).
    """
    # Define the log message format
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    # Create a file handler to write logs to a file
    file_handler = logging.FileHandler(log_file)        
    file_handler.setFormatter(formatter)
    
    # Create a stream handler to output logs to the console
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)

    # Get the logger instance
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Add handlers to the logger only if they haven't been added before
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)

    return logger

# Create and export specific logger instances for the application
producer_logger = setup_logger('producer', PRODUCER_LOG_FILE)
consumer_logger = setup_logger('consumer', CONSUMER_LOG_FILE)