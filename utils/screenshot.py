import pyautogui
import os
from config import SCREENSHOT_NAME

def take_screenshot():
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    path = f"screenshots/{SCREENSHOT_NAME}"
    screenshot = pyautogui.screenshot()
    screenshot.save(path)
    return path

def save_screenshot():
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    path = f"screenshots/{SCREENSHOT_NAME}"
    screenshot = pyautogui.screenshot()
    screenshot.save(path)
    return path



