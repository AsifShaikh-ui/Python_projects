from datetime import datetime, timezone
from itertools import count
from fastapi import FastAPI, Query, HTTPException
from notes_api.models import Note, NoteCreate, NoteUpdate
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
def get_note(note_id: int):

    if note_id not in notes:
        raise HTTPException(status_code=404, detail= f"Note {note_id} not found")
    return notes[note_id]

@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int) -> None:

    if note_id not in notes:
        raise HTTPException(status_code=404, detail= f"Note {note_id} not found")
    del notes[note_id]

@app.put("/notes/{note_id}") 
def replace_note(note_id : int, note_in: NoteCreate) -> Note:

    if note_id not in notes:
        raise HTTPException(status_code=404, detail= f"Note {note_id} not found")

    update_note = notes[note_id].model_copy(update=note_in.model_dump())
    notes[note_id] = update_note
    return update_note

@app.patch("/notes/{note_id}")
def update_note(note_id: int, note_update: NoteUpdate) -> Note:

    if note_id not in notes:
        raise HTTPException(status_code=404, detail= f"Note {note_id} not found")

    changes = note_update.model_dump(exclude_unset=True, exclude_none=True)
    update_note = notes[note_id].model_cop(update=changes)
    notes[note_id] = update_note
    return update_note

