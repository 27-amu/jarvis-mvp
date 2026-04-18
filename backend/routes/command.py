from fastapi import APIRouter
from ..schemas import CommandRequest

router = APIRouter()

def normalize_command(text: str) -> str:
    text = text.lower().strip()

    wake_words = ["hey jarvis", "jarvis"]
    for wake_word in wake_words:
        if text.startswith(wake_word):
            text = text[len(wake_word):].strip()

    filler_words = ["please", "today", "now", "can you", "let's", "lets"]
    for word in filler_words:
        text = text.replace(word, "")

    return " ".join(text.split())

@router.post("/execute-command")
def execute_command(req: CommandRequest):
    text = normalize_command(req.text)

    if any(p in text for p in ["open chrome", "launch chrome", "start chrome"]):
        return {"action": "open_app", "target": "chrome", "status": "success"}

    if any(p in text for p in ["open spotify", "launch spotify", "start spotify"]):
        return {"action": "open_app", "target": "spotify", "status": "success"}
    if any(p in text for p in ["open whatsapp", "launch whatsapp", "start whatsapp"]):
        return {"action": "open_app", "target": "whatsapp", "status": "success"}
    if "take screenshot" in text:
        return {"action": "take_screenshot", "target": "screen", "status": "success"}

    return {"action": "none", "target": "", "status": "command_not_recognized"}
