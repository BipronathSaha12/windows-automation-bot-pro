# This file contains the main entry point for the Windows Automation Bot
import argparse
from utils import timer
from utils.logger import setup_logger
from utils.screenshot import take_screenshot
from utils.timer import ExecutionTimer
from utils.notepad_automation import automate_notepad, describe_in_notepad, save_notepad_file

def main(custorm_text=None):    
    logger = setup_logger()
    timer = ExecutionTimer() 
    logger.info("Automation started")

    try:
        logger.info("Automation started")
        timer.start()

        automate_notepad()
        logger.info("Notepad opened")

        text = custorm_text if custorm_text else DEFAULT_TEXT
        describe_in_notepad(text)
        logger.info("Text typed")

        filename = save_notepad_file()
        logger.info(f"File saved as {filename}")

        screenshot_path = take_screenshot()
        logger.info(f"Screenshot saved at {screenshot_path}")

        execution_time = timer.stop()
        logger.info(f"Execution completed in {execution_time} seconds")

        print(f"\nAutomation completed successfully in {execution_time} seconds.")

    except Exception as e:
        logger.error(f"Error occurred: {e}")
        print("Automation failed. Check logs for details.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", help="Custom text to type")
    args = parser.parse_args()

    main(args.text)