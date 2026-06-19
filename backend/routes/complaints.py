# Complaint management routes
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import Optional, List
import os, shutil, uuid
from datetime import datetime
from backend.database import get_db
from backend.models import Complaint
from backend.schemas import ComplaintResponse, ComplaintUpdate
from backend.ai.nlp import classify_complaint
from backend.ai.priority import detect_priority
from backend.ai.vision import get_damage_assessment
from backend.utils.helpers import generate_ticket_id

router = APIRouter(prefix="/complaints", tags=["Complaints"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/report", response_model=ComplaintResponse)
async def report_complaint(
    citizen_name: str = Form(...),
    citizen_email: str = Form(...),
    description: str = Form(...),
    location: str = Form(...),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """Submit a new civic complaint with AI classification."""
    # AI processing
    category = classify_complaint(description)
    priority = detect_priority(description)
    ai_notes = f"Auto-classified as '{category}' with '{priority}' priority."

    # Handle image upload
    image_path = None
    if image and image.filename:
        ext = os.path.splitext(image.filename)[1]
        filename = f"{uuid.uuid4()}{ext}"
        image_path = os.path.join(UPLOAD_DIR, filename)
        with open(image_path, "wb") as f:
            shutil.copyfileobj(image.file, f)
        vision_result = get_damage_assessment(image_path)
        ai_notes += f" Vision analysis: {vision_result}"

    complaint = Complaint(
        citizen_name=citizen_name,
        citizen_email=citizen_email,
        description=description,
        location=location,
        category=category,
        priority=priority,
        ai_analysis=ai_notes,
        image_path=image_path,
        status="Pending",
    )
    db.add(complaint)
    db.flush()  # Get ID before commit
    complaint.ticket_id = generate_ticket_id(complaint.id)
    db.commit()
    db.refresh(complaint)
    return complaint

@router.get("", response_model=List[ComplaintResponse])
def get_all_complaints(
    status: Optional[str] = None,
    category: Optional[str] = None,
    priority: Optional[str] = None,
    email: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Retrieve complaints with optional filters."""
    query = db.query(Complaint)
    if status:
        query = query.filter(Complaint.status == status)
    if category:
        query = query.filter(Complaint.category == category)
    if priority:
        query = query.filter(Complaint.priority == priority)
    if email:
        query = query.filter(Complaint.citizen_email == email)
    return query.order_by(Complaint.created_at.desc()).all()

@router.get("/{complaint_id}", response_model=ComplaintResponse)
def get_complaint(complaint_id: int, db: Session = Depends(get_db)):
    """Get a specific complaint by ID."""
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint

@router.put("/update/{complaint_id}", response_model=ComplaintResponse)
def update_complaint(
    complaint_id: int,
    update_data: ComplaintUpdate,
    db: Session = Depends(get_db)
):
    """Officer updates complaint status or adds notes."""
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    if update_data.status:
        complaint.status = update_data.status
    if update_data.officer_notes:
        complaint.officer_notes = update_data.officer_notes
    complaint.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(complaint)
    return complaint

@router.delete("/{complaint_id}")
def delete_complaint(complaint_id: int, db: Session = Depends(get_db)):
    """Delete a complaint (admin only in production)."""
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    db.delete(complaint)
    db.commit()
    return {"message": "Complaint deleted successfully"}
