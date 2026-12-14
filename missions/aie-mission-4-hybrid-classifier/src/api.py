"""Serve the classifier. Run from the repo root: uvicorn api:app --app-dir src --reload"""
from fastapi import FastAPI
from pydantic import BaseModel
from pipeline import classify

app = FastAPI(title="Hybrid log classifier")

class In(BaseModel):
    line: str

@app.post("/classify")
def classify_line(body: In):
    return classify(body.line)
