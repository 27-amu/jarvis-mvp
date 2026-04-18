# Jarvis MVP Final

Cross-platform voice assistant starter project with:

- Vosk speech recognition
- FastAPI backend
- PostgreSQL via Docker
- Local OS executors for macOS and Windows

## Architecture

Microphone -> Vosk -> recognized text -> FastAPI -> action response -> local executor

The backend decides what to do.
The local client decides how to do it on the current OS.

## 1) Start backend + database

```bash
docker compose up --build
```

API docs:
- http://localhost:8000/docs

## 2) Install client dependencies locally

Use your local Python environment:

```bash
pip install -r requirements.txt
```

## 3) Download Vosk model

Download a small English Vosk model and extract it into:

```bash
models/vosk-model-small-en-us-0.15
```

Change the model path in `client/voice_client.py` if needed.

## 4) Run voice client locally

Open a second terminal in the project root:

```bash
python client/voice_client.py
```

## Example voice commands

- Hey Jarvis open chrome
- Jarvis launch chrome
- Hey Jarvis open spotify
- Hey Jarvis take screenshot

## Notes

- macOS may ask for microphone and automation permissions.
- Desktop actions happen on the local machine, not inside Docker.
- Windows screenshot code is left as a placeholder for the next step.

## Current endpoints

- POST /execute-command
- GET /health
