"""
NCIP - National Civic Intelligence Platform
Main FastAPI application entry point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os

from backend.database import engine, Base
from backend.models import User, Complaint  # noqa: F401 - needed for table creation
from backend.routes import auth, complaints, analytics, chatbot
from backend.utils.config import ALLOWED_ORIGINS

# Create all database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="National Civic Intelligence Platform",
    description="AI-powered civic complaint management system",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware - allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, use ALLOWED_ORIGINS
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount uploads directory for serving images
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
# -------------------------
# Serve Frontend
# -------------------------

FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")

# CSS
app.mount("/css", StaticFiles(directory=os.path.join(FRONTEND_DIR, "css")), name="css")

# JavaScript
app.mount("/js", StaticFiles(directory=os.path.join(FRONTEND_DIR, "js")), name="js")

# Images (only if present)
images_path = os.path.join(FRONTEND_DIR, "images")
if os.path.exists(images_path):
    app.mount("/images", StaticFiles(directory=images_path), name="images")

# Register all route modules
app.include_router(auth.router)
app.include_router(complaints.router)
app.include_router(analytics.router)
app.include_router(chatbot.router)

@app.get("/", include_in_schema=False)
async def home():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "NCIP Backend"}

# Seed demo data on startup
@app.on_event("startup")
def seed_demo_data():
    """Seed database with demo users and complaints if empty."""
    from backend.database import SessionLocal
    from backend.models import User, Complaint
    from backend.auth import get_password_hash
    from backend.utils.helpers import generate_ticket_id
    from datetime import datetime, timedelta
    import random

    db = SessionLocal()
    try:
        if db.query(User).count() == 0:
            # Create demo users
            users = [
                User(name="Demo Citizen", email="citizen@demo.com",
                     hashed_password=get_password_hash("demo123"), role="citizen"),
                User(name="Officer Rajan", email="officer@demo.com",
                     hashed_password=get_password_hash("demo123"), role="officer"),
                User(name="Admin User", email="admin@demo.com",
                     hashed_password=get_password_hash("demo123"), role="admin"),
            ]
            for u in users:
                db.add(u)
            db.commit()

        if db.query(Complaint).count() == 0:
            sample_complaints = [
                ("Rajesh Kumar", "rajesh@example.com", "Large pothole on main road causing accidents and traffic jams", "MG Road, Bangalore", "Road Issue", "High"),
                ("Priya Sharma", "priya@example.com", "Garbage overflow near market area, extremely bad smell and health hazard", "Koramangala, Bangalore", "Sanitation", "Medium"),
                ("Amit Singh", "amit@example.com", "Water pipe burst on residential street, water logging everywhere", "Indiranagar, Bangalore", "Water Supply", "High"),
                ("Sunita Reddy", "sunita@example.com", "Three streetlights not working on dark road, very unsafe at night", "HSR Layout, Bangalore", "Electricity", "Medium"),
                ("Mohammed Ali", "ali@example.com", "Blocked drain causing flooding during rains in our area", "Whitefield, Bangalore", "Drainage", "High"),
                ("Kavitha Nair", "kavitha@example.com", "Minor crack in footpath near bus stop", "Jayanagar, Bangalore", "Road Issue", "Low"),
                ("Ravi Patel", "ravi@example.com", "Garbage not collected for a week in our colony", "Electronic City, Bangalore", "Sanitation", "Medium"),
                ("Deepa Menon", "deepa@example.com", "No water supply for 3 days in our apartment complex", "Marathahalli, Bangalore", "Water Supply", "High"),
            ]
            statuses = ["Pending", "In Progress", "Resolved", "Pending", "In Progress", "Resolved", "Pending", "Resolved"]
            for i, (name, email, desc, loc, cat, pri) in enumerate(sample_complaints):
                c = Complaint(
                    citizen_name=name, citizen_email=email,
                    description=desc, location=loc,
                    category=cat, priority=pri,
                    status=statuses[i],
                    ai_analysis=f"Auto-classified as '{cat}' with '{pri}' priority.",
                    created_at=datetime.utcnow() - timedelta(days=random.randint(0, 30))
                )
                db.add(c)
                db.flush()
                c.ticket_id = generate_ticket_id(c.id)
            db.commit()
    finally:
        db.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
