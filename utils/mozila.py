# mozila automation using pyautogui
import pyautogui
import time
from config import DELAY_SHORT, DELAY_MEDIUM, DELAY_LONG
def automate_mozilla():
    # Open Mozilla Firefox
    pyautogui.press('win')
    time.sleep(DELAY_SHORT)
    pyautogui.write("firefox")
    time.sleep(DELAY_SHORT)
    pyautogui.press("enter")
    time.sleep(DELAY_LONG)
    # Open Google
    pyautogui.write("https://www.google.com")
    pyautogui.press("enter")
    time.sleep(DELAY_LONG)
    # Search for something
    pyautogui.write("Python automation with pyautogui")
    pyautogui.press("enter")
    time.sleep(DELAY_LONG)
    # Scroll Down 
    pyautogui.scroll(-500)
    time.sleep(DELAY_SHORT)
    # Scroll Up
    pyautogui.scroll(500)
    time.sleep(DELAY_SHORT)
    # Close Mozilla Firefox 
    pyautogui.hotkey('alt', 'f4')
    