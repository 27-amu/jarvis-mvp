from pydantic import BaseModel

class CommandRequest(BaseModel):
    text: str

class CommandResponse(BaseModel):
    action: str
    target: str
    status: str
