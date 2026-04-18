import subprocess
from datetime import datetime

def open_chrome():
    subprocess.run(["open", "-a", "Google Chrome"], check=False)

def open_spotify():
    subprocess.run(["open", "-a", "Spotify"], check=False)

def take_screenshot():
    filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    subprocess.run(["screencapture", filename], check=False)
    print(f"Saved {filename}")
