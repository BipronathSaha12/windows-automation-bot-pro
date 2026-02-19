# Notepad automation utility for Windows Automation Bot
from fileinput import filename
import pyautogui
import time
import datetime
from config import DELAY_MEDIUM, DELAY_SHORT, Desscription as description
def automate_notepad():
    # Open Notepad 
    pyautogui.press('win')
    time.sleep(DELAY_SHORT)
    pyautogui.write('notepad')
    pyautogui.press('enter')
    time.sleep(DELAY_MEDIUM)  # Wait for Notepad to open
    
def describe_in_notepad(text):
    # Type the description in Notepad
    pyautogui.write(text, interval=0.05)
    time.sleep(DELAY_SHORT)  # Wait for typing to finish
    
def save_notepad_file():
    # Save the file 
    pyautogui.hotkey('ctrl', 's')
    time.sleep(DELAY_SHORT)
    pyautogui.write('automation_description.txt')
    pyautogui.press('enter')
    time.sleep(DELAY_SHORT)  # Wait for the file to save
    
    return "automation_description.txt"