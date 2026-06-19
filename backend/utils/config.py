# Configuration settings for NCIP
import os

SECRET_KEY = os.getenv("SECRET_KEY", "ncip-secret-key-2024-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

DATABASE_URL = "sqlite:///./ncip.db"

# CORS origins allowed
ALLOWED_ORIGINS = [
    "http://localhost",
    "http://localhost:8080",
    "http://127.0.0.1",
    "http://127.0.0.1:8080",
    "null",  # for file:// protocol
]
