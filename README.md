# 🏛 NCIP — National Civic Intelligence Platform

AI-powered citizen grievance management system built with FastAPI, Python NLP, and vanilla JavaScript.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip
- (Optional) Docker & Docker Compose

---

## 📦 Installation

```bash
# 1. Clone / extract the project
cd project1

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Run the backend
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# 4. Open the frontend
# Open frontend/index.html in your browser
# OR serve it with Python:
cd frontend && python -m http.server 8080
# Then visit: http://localhost:8080
```

---

## 🐳 Docker Deployment

```bash
# From the project root
cd docker
docker-compose up --build

# Backend: http://localhost:8000
# Frontend: http://localhost:8080
# API Docs: http://localhost:8000/api/docs
```

---

## 🔑 Demo Credentials

| Role    | Email              | Password |
|---------|-------------------|----------|
| Citizen | citizen@demo.com  | demo123  |
| Officer | officer@demo.com  | demo123  |
| Admin   | admin@demo.com    | demo123  |

---

## 🌐 API Endpoints

| Method | Endpoint                      | Description               |
|--------|-------------------------------|---------------------------|
| POST   | /auth/login                   | User login                |
| POST   | /auth/register                | User registration         |
| POST   | /complaints/report            | Submit new complaint      |
| GET    | /complaints                   | List all complaints       |
| GET    | /complaints/{id}              | Get specific complaint    |
| PUT    | /complaints/update/{id}       | Update complaint status   |
| GET    | /analytics/summary            | Analytics summary         |
| GET    | /analytics/monthly            | Monthly trends            |
| POST   | /chatbot/ask                  | Ask AI chatbot            |
| GET    | /api/docs                     | Swagger UI documentation  |

---

## 📊 Example API Responses

### POST /complaints/report
```json
{
  "id": 9,
  "ticket_id": "NCIP-00009",
  "citizen_name": "Rajesh Kumar",
  "citizen_email": "rajesh@example.com",
  "description": "Large pothole on main road causing accidents",
  "location": "MG Road, Bangalore",
  "category": "Road Issue",
  "priority": "High",
  "status": "Pending",
  "ai_analysis": "Auto-classified as 'Road Issue' with 'High' priority.",
  "created_at": "2024-01-15T10:30:00"
}
```

### GET /analytics/summary
```json
{
  "total_complaints": 8,
  "pending": 3,
  "in_progress": 2,
  "resolved": 3,
  "rejected": 0,
  "categories": {
    "Road Issue": 2,
    "Sanitation": 2,
    "Water Supply": 2,
    "Electricity": 1,
    "Drainage": 1
  },
  "priorities": {
    "High": 4,
    "Medium": 3,
    "Low": 1
  }
}
```

### POST /chatbot/ask
**Request:** `{"message": "how to report complaint"}`
```json
{
  "reply": "To report a civic issue, follow these steps:\n\n1. Go to the Report Issue page\n2. Fill in your name and email\n3. Describe the problem in detail\n4. Enter the exact location\n5. Optionally upload an image\n6. Click Submit Complaint\n\nYou'll receive a unique Ticket ID to track your complaint.",
  "suggestions": ["How to check status?", "What categories exist?", "Contact officer"]
}
```

---

## 🏗 Project Structure

```
project1/
├── frontend/           # HTML/CSS/JS frontend
│   ├── index.html
│   ├── login.html
│   ├── report_issue.html
│   ├── citizen_dashboard.html
│   ├── officer_dashboard.html
│   ├── analytics.html
│   ├── chatbot.html
│   ├── about.html
│   ├── contact.html
│   ├── css/style.css
│   └── js/script.js
├── backend/            # FastAPI backend
│   ├── main.py         # App entry point + seeding
│   ├── database.py     # SQLAlchemy setup
│   ├── models.py       # Database models
│   ├── schemas.py      # Pydantic schemas
│   ├── auth.py         # JWT authentication
│   ├── routes/         # API route modules
│   │   ├── auth.py
│   │   ├── complaints.py
│   │   ├── analytics.py
│   │   └── chatbot.py
│   ├── ai/             # AI modules
│   │   ├── nlp.py      # Complaint classification
│   │   ├── priority.py # Priority detection
│   │   ├── vision.py   # Image analysis (Pillow)
│   │   └── chatbot_ai.py # Chatbot responses
│   └── utils/
│       ├── config.py
│       └── helpers.py
├── data/               # Sample data
├── docker/             # Docker deployment
├── requirements.txt
└── README.md
```

---

## 🧠 AI Modules

### NLP Classification (`backend/ai/nlp.py`)
- Keyword-based matching
- Categories: Road Issue, Sanitation, Water Supply, Electricity, Drainage, Public Safety

### Priority Detection (`backend/ai/priority.py`)
- High: accident, danger, flood, fire, emergency
- Medium: pothole, garbage, leak, broken
- Low: minor, cosmetic, small

### Vision Analysis (`backend/ai/vision.py`)
- Uses Pillow for image metadata
- Returns image dimensions, format, and civic relevance placeholder
- Ready for integration with real CV models

---

## 📄 License
Government Open Data License — For educational and civic purposes.
