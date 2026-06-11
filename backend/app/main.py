# app/main.py

from fastapi import FastAPI
from app.db.db import engine
from sqlalchemy import text

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Data Explorer AI running"}


@app.get("/health")
def health():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))

    return {"database": "connected"}