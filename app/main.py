from fastapi import FastAPI
from app.core.db import Base, engine
import app.models

def init_db():
    Base.metadata.create_all(bind=engine)

app = FastAPI(title = "TCGUOH")

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/")
def root():
    return {"Status": "ok", "message": "TCGOUH SOB SOB SOB"}
    