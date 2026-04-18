import os
from datetime import datetime

def open_chrome():
    os.system("start chrome")

def open_spotify():
    os.system("start spotify")

def take_screenshot():
    filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    print(f"Windows screenshot placeholder. Save as: {filename}")
    print("Add pyautogui or PIL.ImageGrab later for full Windows screenshot support.")
