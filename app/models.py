from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.postgresql import JSON
from app.database import Base

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, index=True)
    note = Column(String)
    embedding = Column(JSON)