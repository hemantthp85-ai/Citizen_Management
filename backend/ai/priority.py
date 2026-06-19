"""
AI Priority Detection Module
Determines complaint urgency level based on keywords and context.
"""

HIGH_PRIORITY_KEYWORDS = [
    "accident", "danger", "flood", "fire", "emergency", "urgent", "critical",
    "hazard", "electric shock", "gas leak", "explosion", "injury", "death",
    "unsafe", "collapsing", "burning", "bleeding", "severe", "immediate"
]

MEDIUM_PRIORITY_KEYWORDS = [
    "pothole", "garbage", "leak", "broken", "damage", "overflow", "blocked",
    "missing", "faulty", "not working", "failure", "problem", "issue",
    "waterlog", "stagnant", "foul", "smell"
]

LOW_PRIORITY_KEYWORDS = [
    "minor", "small", "slight", "little", "cosmetic", "aesthetic",
    "paint", "signage", "suggestion", "improvement", "request"
]

def detect_priority(description: str) -> str:
    """
    Detect priority level of a complaint.
    Returns: 'High', 'Medium', or 'Low'
    """
    text = description.lower()

    high_score = sum(1 for kw in HIGH_PRIORITY_KEYWORDS if kw in text)
    medium_score = sum(1 for kw in MEDIUM_PRIORITY_KEYWORDS if kw in text)
    low_score = sum(1 for kw in LOW_PRIORITY_KEYWORDS if kw in text)

    # High priority overrides everything
    if high_score > 0:
        return "High"
    elif medium_score > low_score:
        return "Medium"
    elif low_score > 0:
        return "Low"
    else:
        return "Medium"  # Default to medium

def calculate_urgency_score(description: str) -> dict:
    """Return detailed urgency analysis."""
    text = description.lower()
    return {
        "high_matches": [kw for kw in HIGH_PRIORITY_KEYWORDS if kw in text],
        "medium_matches": [kw for kw in MEDIUM_PRIORITY_KEYWORDS if kw in text],
        "low_matches": [kw for kw in LOW_PRIORITY_KEYWORDS if kw in text],
        "final_priority": detect_priority(description)
    }
