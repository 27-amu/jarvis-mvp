from fastapi import FastAPI
from .routes import command
from .database import Base, engine

app = FastAPI(title="Jarvis MVP API", version="1.0.0")

Base.metadata.create_all(bind=engine)
app.include_router(command.router)

@app.get("/health")
def health():
    return {"status": "ok"}
