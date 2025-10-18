from pydantic import BaseModel

class NoteRequest(BaseModel):
    patient_id: str
    note: str

class NoteResponse(BaseModel):
    patient_id: str
    note: str
    similarity: float
