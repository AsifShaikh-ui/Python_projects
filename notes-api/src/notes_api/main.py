from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"message" : "Welcome to notes api welcome endpoint"}

@app.get("/health")
def health():
    return {"status" : "OK"}