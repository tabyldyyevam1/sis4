from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "ok", "service": "Teams Lecture Summarizer test"}

@app.get("/health")
def health():
    return {"health": "healthy"}
