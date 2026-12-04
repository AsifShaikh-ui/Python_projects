from datetime import datetime, timezone
from itertools import count
from fastapi import FastAPI, Query
from notes_api.models import Note, NoteCreate
from pydantic import BaseModel, Field
from typing import Annotated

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


@app.get("/notes")
def list_notes(
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    search: str | None = None,
) -> list[Note]:
    results = list(notes.values())

    if search is not None:
        results = [note for note in results if search.lower() in note.title.lower()]

    return results[:limit]


@app.get("/notes/{note_id}")
def view_notes(note_id: int):

    if note_id in notes:
        return notes[note_id]