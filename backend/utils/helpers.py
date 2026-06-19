# Helper utility functions
from datetime import datetime

def format_datetime(dt: datetime) -> str:
    """Format datetime to readable string."""
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def sanitize_text(text: str) -> str:
    """Basic text sanitization."""
    return text.strip().replace("<", "&lt;").replace(">", "&gt;")

def generate_ticket_id(complaint_id: int) -> str:
    """Generate a human-readable ticket ID."""
    return f"NCIP-{complaint_id:05d}"
