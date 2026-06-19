"""
AI Chatbot Module
Handles citizen queries with rule-based responses.
"""

from typing import Tuple

# Knowledge base: patterns → (response, suggestions)
KNOWLEDGE_BASE = [
    {
        "triggers": ["how to report", "report complaint", "submit complaint", "file complaint", "register complaint"],
        "response": (
            "To report a civic issue, follow these steps:\n\n"
            "1. Go to the **Report Issue** page\n"
            "2. Fill in your name and email\n"
            "3. Describe the problem in detail\n"
            "4. Enter the exact location\n"
            "5. Optionally upload an image\n"
            "6. Click **Submit Complaint**\n\n"
            "You'll receive a unique Ticket ID to track your complaint."
        ),
        "suggestions": ["How to check status?", "What categories exist?", "Contact officer"]
    },
    {
        "triggers": ["check status", "track complaint", "complaint status", "ticket status", "where is my complaint"],
        "response": (
            "To check your complaint status:\n\n"
            "1. Log into your **Citizen Dashboard**\n"
            "2. View all your submitted complaints\n"
            "3. Each complaint shows: Pending → In Progress → Resolved\n\n"
            "You can also search by your **Ticket ID** (format: NCIP-XXXXX)."
        ),
        "suggestions": ["How to report?", "What is processing time?", "Escalate complaint"]
    },
    {
        "triggers": ["pothole", "road damage", "broken road", "road issue"],
        "response": (
            "For road and pothole issues:\n\n"
            "• Report under category **Road Issue**\n"
            "• Include the exact street name or landmark\n"
            "• Attach a photo if possible\n"
            "• High-traffic potholes are prioritized automatically\n\n"
            "Road issues are typically resolved within **7–14 working days**."
        ),
        "suggestions": ["How to report?", "Check my complaint", "Report flooding"]
    },
    {
        "triggers": ["garbage", "waste", "trash", "rubbish", "sanitation"],
        "response": (
            "For garbage and sanitation issues:\n\n"
            "• Report under **Sanitation** category\n"
            "• Specify if it's overflow, illegal dumping, or missed collection\n"
            "• Overflowing bins near hospitals/schools get **High Priority**\n\n"
            "Sanitation complaints are addressed within **3–5 working days**."
        ),
        "suggestions": ["Report road issue", "Water leakage help", "Talk to officer"]
    },
    {
        "triggers": ["water", "leak", "pipe", "water supply", "no water"],
        "response": (
            "For water supply and leakage issues:\n\n"
            "• Report under **Water Supply** category\n"
            "• Burst pipes and major leaks are treated as **High Priority**\n"
            "• Include the pipe location and severity\n\n"
            "Emergency water issues are addressed within **24–48 hours**."
        ),
        "suggestions": ["Report drainage issue", "Streetlight problem", "How to report?"]
    },
    {
        "triggers": ["streetlight", "light", "electricity", "power outage", "dark road"],
        "response": (
            "For streetlight and electricity issues:\n\n"
            "• Report under **Electricity** category\n"
            "• Note the pole number or nearest landmark\n"
            "• Dark roads affecting safety are treated as **High Priority**\n\n"
            "Streetlight repairs typically take **5–10 working days**."
        ),
        "suggestions": ["Report road damage", "Check complaint status", "Contact authority"]
    },
    {
        "triggers": ["drain", "flood", "waterlog", "blocked drain", "sewer"],
        "response": (
            "For drainage and flooding issues:\n\n"
            "• Report under **Drainage** category\n"
            "• Active flooding is treated as **High Priority Emergency**\n"
            "• Include the area affected and water depth if possible\n\n"
            "Flooding emergencies are escalated immediately."
        ),
        "suggestions": ["Report water leakage", "Check my complaint", "Emergency contact"]
    },
    {
        "triggers": ["how long", "processing time", "when resolved", "eta", "timeline"],
        "response": (
            "Typical resolution timelines:\n\n"
            "🔴 **High Priority** (floods, fire, accidents): 24–48 hours\n"
            "🟡 **Medium Priority** (potholes, garbage): 5–10 working days\n"
            "🟢 **Low Priority** (minor cosmetic): 15–30 working days\n\n"
            "Priority is automatically detected by our AI system."
        ),
        "suggestions": ["Check my status", "Escalate complaint", "How to report?"]
    },
    {
        "triggers": ["contact", "officer", "speak", "talk", "phone", "email authority"],
        "response": (
            "To contact civic authorities:\n\n"
            "• **Email**: complaints@ncip.gov\n"
            "• **Helpline**: 1800-CIVIC-HELP (Mon–Sat, 9AM–6PM)\n"
            "• **Emergency**: 112\n\n"
            "For urgent matters, use the **Contact** page to submit a direct message."
        ),
        "suggestions": ["Report emergency", "Check my complaint", "How to report?"]
    },
    {
        "triggers": ["hello", "hi", "hey", "good morning", "good evening", "namaste"],
        "response": (
            "Hello! 👋 Welcome to the **National Civic Intelligence Platform**.\n\n"
            "I'm your civic assistant. I can help you with:\n"
            "• Reporting civic problems\n"
            "• Tracking complaint status\n"
            "• Understanding resolution timelines\n"
            "• Connecting you with the right authority\n\n"
            "How can I help you today?"
        ),
        "suggestions": ["Report a complaint", "Check complaint status", "Contact officer"]
    },
]

DEFAULT_RESPONSE = (
    "I'm not sure I understand your query. Here are some things I can help with:\n\n"
    "• How to report a complaint\n"
    "• Checking complaint status\n"
    "• Road, Water, Garbage, Drainage issues\n"
    "• Contact information\n\n"
    "Please rephrase your question or choose a suggestion below."
)
DEFAULT_SUGGESTIONS = ["Report complaint", "Check status", "Contact officer", "Processing time"]

def get_chatbot_response(message: str) -> Tuple[str, list]:
    """
    Process user message and return (response, suggestions).
    Uses keyword matching against knowledge base.
    """
    text = message.lower().strip()

    for entry in KNOWLEDGE_BASE:
        for trigger in entry["triggers"]:
            if trigger in text:
                return entry["response"], entry["suggestions"]

    return DEFAULT_RESPONSE, DEFAULT_SUGGESTIONS
