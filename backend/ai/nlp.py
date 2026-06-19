"""
AI NLP Module - Rule-based complaint classification
Classifies complaints into categories based on keywords.
"""

CATEGORY_KEYWORDS = {
    "Road Issue": ["pothole", "road", "crack", "pavement", "street damage", "bump", "asphalt", "broken road"],
    "Sanitation": ["garbage", "waste", "trash", "litter", "dump", "overflow", "rubbish", "smell", "filth"],
    "Water Supply": ["water", "pipe", "leak", "burst", "no water", "supply", "tap", "drainage water"],
    "Electricity": ["streetlight", "light", "electric", "power", "outage", "wire", "cable", "transformer"],
    "Drainage": ["drain", "flood", "waterlog", "sewer", "blocked drain", "overflow drain", "stagnant"],
    "Public Safety": ["accident", "danger", "unsafe", "hazard", "crime", "fire", "emergency"],
    "Parks & Recreation": ["park", "garden", "tree", "bench", "playground", "grass", "greenery"],
    "Noise Pollution": ["noise", "loud", "sound", "music", "party", "construction noise"],
}

def classify_complaint(description: str) -> str:
    """
    Classify a complaint description into a category using keyword matching.
    Returns the best matching category or 'General' if no match found.
    """
    text = description.lower()
    scores = {}

    for category, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in text)
        if score > 0:
            scores[category] = score

    if not scores:
        return "General"

    # Return category with highest keyword match count
    return max(scores, key=scores.get)

def extract_location_hints(description: str) -> list:
    """Extract potential location hints from description text."""
    location_keywords = ["near", "at", "in front of", "behind", "beside", "opposite", "next to"]
    hints = []
    words = description.lower().split()
    for i, word in enumerate(words):
        if word in location_keywords and i + 1 < len(words):
            hints.append(" ".join(words[i:i+3]))
    return hints
