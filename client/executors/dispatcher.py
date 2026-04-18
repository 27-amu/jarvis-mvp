import platform
from client.executors import mac_executor, windows_executor

def execute_local_action(action: str, target: str):
    system = platform.system()

    if system == "Darwin":
        executor = mac_executor
    elif system == "Windows":
        executor = windows_executor
    else:
        return "Unsupported OS"

    if action == "open_app" and target == "chrome":
        executor.open_chrome()
        return "Chrome opened locally"

    if action == "open_app" and target == "spotify":
        executor.open_spotify()
        return "Spotify opened locally"

    if action == "take_screenshot":
        executor.take_screenshot()
        return "Screenshot taken locally"

    return "No local action executed"
