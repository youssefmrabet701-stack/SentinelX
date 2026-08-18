from sqlalchemy import Column, Integer, String, DateTime, Text
from app.core.database import Base
from datetime import datetime


class Event(Base):
    __tablename__ = 'events'
    id = Column(Integer, primary_key=True, index=True)
    source_ip = Column(String(45), nullable=False)
    dest_port = Column(Integer)
    protocol = Column(String(10))
    event_type = Column(String(50), nullable=False)
    severity = Column(String(10), default='low')
    raw_data = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)