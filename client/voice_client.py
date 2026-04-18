import json
import queue
import requests
import sounddevice as sd
from vosk import Model, KaldiRecognizer

from client.executors.dispatcher import execute_local_action

MODEL_PATH = "models/vosk-model-en-us-0.22"
FASTAPI_URL = "http://localhost:8001/execute-command"
SAMPLE_RATE = 16000

audio_queue = queue.Queue()

def audio_callback(indata, frames, time, status):
    if status:
        print("Audio status:", status)
    audio_queue.put(bytes(indata))

def contains_wake_word(text: str) -> bool:
    text = text.lower()
    return "jarvis" in text or "hey jarvis" in text

def send_to_backend(text: str):
    response = requests.post(FASTAPI_URL, json={"text": text}, timeout=10)
    response.raise_for_status()
    return response.json()

def main():
    print("Loading Vosk model...")
    model = Model(MODEL_PATH)
    recognizer = KaldiRecognizer(model, SAMPLE_RATE)

    print("Jarvis is listening... Try: 'Hey Jarvis open chrome'")

    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=audio_callback,
    ):
        while True:
            data = audio_queue.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "").strip()

                if not text:
                    continue

                print(f"Recognized: {text}")

                if not contains_wake_word(text):
                    print("Wake word not detected. Ignoring.")
                    continue

                try:
                    backend_response = send_to_backend(text)
                    print("Backend response:", backend_response)

                    action = backend_response.get("action", "none")
                    target = backend_response.get("target", "")

                    local_result = execute_local_action(action, target)
                    print(local_result)

                except requests.RequestException as e:
                    print("Failed to call backend:", e)
                except Exception as e:
                    print("Unexpected error:", e)

if __name__ == "__main__":
    main()
