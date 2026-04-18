from sqlalchemy import Column, Integer, String
from .database import Base

class CommandLog(Base):
    __tablename__ = "command_logs"

    id = Column(Integer, primary_key=True, index=True)
    spoken_text = Column(String, nullable=False)
    action = Column(String, nullable=False)
    target = Column(String, nullable=False)
    status = Column(String, nullable=False)
