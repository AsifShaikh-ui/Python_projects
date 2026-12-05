from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

class NoteNotFoundError(Exception):

    def __init__(self, note_id: int):
        self.note_id = note_id
        super().__init__(f"Note {note_id} not found")

def error_body(error: str, message: str, details=None) -> dict:
    body = {
        "error" : error,
        "message" : message
        }
    if details is not None:
        body["details"] = details
    return body

async def note_not_found_error(request: Request, exc: NoteNotFoundError) -> JSONResponse:
    return JSONResponse(
        status_code=404,
        content=error_body("not_found", str(exc))
    )

async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content=error_body("Validation_error", "Request Validation Failed",jsonable_encoder(exc.errors()))
    )

async def unexpected_erorr_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content=error_body("internal_error", "Something went Wrong")
    )

def register_all_handlers(app: FastAPI) -> None:
    app.add_exception_handler(NoteNotFoundError, note_not_found_error)
    app.add_exception_handler(RequestValidationError, validation_error_handler)
    app.add_exception_handler_(Exception, unexpected_erorr_handler)