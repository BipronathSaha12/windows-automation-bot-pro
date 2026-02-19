# Logger utility for Windows Automation Bot
import logging 
import os

def setup_logger():
    # Configure the logger
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(os.path.join(os.path.dirname(__file__), '..', 'logs', 'automation.log')),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger()
    