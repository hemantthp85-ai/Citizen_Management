# Pydantic schemas for request/response validation
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# --- Auth Schemas ---
class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: str = "citizen"

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    user_name: str
    user_role: str

# --- Complaint Schemas ---
class ComplaintCreate(BaseModel):
    citizen_name: str
    citizen_email: str
    description: str
    location: str

class ComplaintUpdate(BaseModel):
    status: Optional[str] = None
    officer_notes: Optional[str] = None

class ComplaintResponse(BaseModel):
    id: int
    ticket_id: str
    citizen_name: str
    citizen_email: str
    description: str
    location: str
    category: str
    priority: str
    status: str
    ai_analysis: Optional[str] = None
    officer_notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# --- Analytics Schema ---
class AnalyticsSummary(BaseModel):
    total_complaints: int
    pending: int
    in_progress: int
    resolved: int
    rejected: int
    categories: dict
    priorities: dict

# --- Chatbot Schemas ---
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str
    suggestions: list[str] = []
