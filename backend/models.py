# SQLAlchemy database models
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base
import enum

class UserRole(str, enum.Enum):
    citizen = "citizen"
    officer = "officer"
    admin = "admin"

class ComplaintStatus(str, enum.Enum):
    pending = "Pending"
    in_progress = "In Progress"
    resolved = "Resolved"
    rejected = "Rejected"

class ComplaintPriority(str, enum.Enum):
    high = "High"
    medium = "Medium"
    low = "Low"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), default=UserRole.citizen)
    created_at = Column(DateTime, default=datetime.utcnow)

    complaints = relationship("Complaint", back_populates="user")

class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(String(20), unique=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    citizen_name = Column(String(100))
    citizen_email = Column(String(100))
    description = Column(Text, nullable=False)
    location = Column(String(255), nullable=False)
    category = Column(String(100), default="General")
    priority = Column(String(20), default=ComplaintPriority.medium)
    status = Column(String(30), default=ComplaintStatus.pending)
    image_path = Column(String(255), nullable=True)
    ai_analysis = Column(Text, nullable=True)
    officer_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="complaints")
