from datetime import datetime, timezone
from itertools import count
from fastapi import FastAPI
from notes_api.models import Note, NoteCreate

app = FastAPI()

notes: dict[int, Note] = {}
id_counter = count(1)

@app.get("/")
def hello():
    return {"message" : "Welcome to notes API"}

@app.get("/health")
def health():
    return {"status" : "OK"}

@app.post("/notes", status_code = 201)
def create_note(note_in : NoteCreate):
    note = Note(
        id= next(id_counter),
        created_at=datetime.now(timezone.utc),
        **note_in.model_dump()
    )
    notes[note.id] = note
    return note
