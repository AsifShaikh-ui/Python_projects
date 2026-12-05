from pydantic import BaseModel, Field
from typing import Annotated, Optional
from datetime import datetime

class NoteCreate(BaseModel):
    title : Annotated[str, Field(min_length=1, max_length=100)]
    content : Annotated[str, Field(min_length=1)]

class Note(NoteCreate):
    id : int
    created_at : datetime

class NoteUpdate(BaseModel):
    title : Annotated[str, Field(min_length=1, max_length=100)] | None = None
    content : Annotated[str, Field(min_length=1)] | None = None