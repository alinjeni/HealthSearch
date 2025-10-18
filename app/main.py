from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from typing import List
import numpy as np

from app.schemas import NoteRequest, NoteResponse
from app.utils import generate_embedding, cosine_similarity
from app.auth import verify_token
from app.database import get_db , Base, engine
from app.models import Note

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HealthSearch API", version="1.0")

@app.post("/add_note", dependencies=[Depends(verify_token)])
def add_note(note: NoteRequest, db: Session = Depends(get_db)):
    embedding = generate_embedding(note.note).tolist()
    db_note = Note(patient_id=note.patient_id, note=note.note, embedding=embedding)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return {"message": "Note added successfully", "patient_id": db_note.patient_id}


@app.get("/search_notes", response_model=List[NoteResponse], dependencies=[Depends(verify_token)])
def search_notes(query: str = Query(..., min_length=2), db: Session = Depends(get_db)):
    notes = db.query(Note).all()
    if not notes:
        raise HTTPException(status_code=404, detail="No notes found")

    query_emb = generate_embedding(query)
    results = []
    for n in notes:
        emb = np.array(n.embedding)
        score = cosine_similarity(query_emb, emb)
        results.append({
            "patient_id": n.patient_id,
            "note": n.note,
            "similarity": round(score, 4)
        })

    top_matches = sorted(results, key=lambda x: x["similarity"], reverse=True)[:3]
    return top_matches
