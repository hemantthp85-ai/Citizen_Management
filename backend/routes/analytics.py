# Analytics routes
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from backend.database import get_db
from backend.models import Complaint
from backend.schemas import AnalyticsSummary

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/summary", response_model=AnalyticsSummary)
def get_analytics_summary(db: Session = Depends(get_db)):
    """Return complete analytics summary for the dashboard."""
    total = db.query(Complaint).count()
    pending = db.query(Complaint).filter(Complaint.status == "Pending").count()
    in_progress = db.query(Complaint).filter(Complaint.status == "In Progress").count()
    resolved = db.query(Complaint).filter(Complaint.status == "Resolved").count()
    rejected = db.query(Complaint).filter(Complaint.status == "Rejected").count()

    # Category distribution
    cat_rows = db.query(Complaint.category, func.count(Complaint.id)).group_by(Complaint.category).all()
    categories = {cat: count for cat, count in cat_rows}

    # Priority distribution
    pri_rows = db.query(Complaint.priority, func.count(Complaint.id)).group_by(Complaint.priority).all()
    priorities = {pri: count for pri, count in pri_rows}

    return AnalyticsSummary(
        total_complaints=total,
        pending=pending,
        in_progress=in_progress,
        resolved=resolved,
        rejected=rejected,
        categories=categories,
        priorities=priorities
    )

@router.get("/monthly")
def get_monthly_stats(db: Session = Depends(get_db)):
    """Return monthly complaint counts for trend charts."""
    from sqlalchemy import extract
    from datetime import datetime

    current_year = datetime.utcnow().year
    rows = (
        db.query(
            extract("month", Complaint.created_at).label("month"),
            func.count(Complaint.id).label("count")
        )
        .filter(extract("year", Complaint.created_at) == current_year)
        .group_by("month")
        .all()
    )
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    data = {months[int(row.month)-1]: row.count for row in rows}
    return {"year": current_year, "monthly": data}
