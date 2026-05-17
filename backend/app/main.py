from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Ahmed Abdulhamid Platform API", version="0.1.0")

class ConsultationRequest(BaseModel):
    name: str
    email: str
    country: Optional[str] = None
    consultation_type: str
    message: Optional[str] = None

class PaymentIntentRequest(BaseModel):
    item_type: str
    item_id: str
    currency: str = "USD"

@app.get("/")
def root():
    return {"message": "Ahmed Abdulhamid Platform API is running."}

@app.get("/api/programs")
def list_programs():
    return [
        {"id": "ai-teachers", "title": "AI for Teachers", "price": 150},
        {"id": "digital-transformation", "title": "Digital Transformation Leadership", "price": 250},
        {"id": "python-ai-students", "title": "Python, AI and Data Science for Students", "price": 120},
    ]

@app.post("/api/consultations")
def create_consultation(request: ConsultationRequest):
    return {"status": "received", "request": request.model_dump()}

@app.post("/api/payments/create-intent")
def create_payment_intent(request: PaymentIntentRequest):
    return {
        "status": "placeholder",
        "message": "Payment provider integration will be added here.",
        "request": request.model_dump(),
    }
