
import os
from urllib.parse import quote_plus
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Application configuration
APP_NAME = "SQL Agent"

# AI provider configuration
AI_PROVIDER = os.getenv("AI_PROVIDER", "mock")

# Gemini API configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Database configuration
DATABASE_USER = os.getenv("DB_USER")
DATABASE_PASSWORD = os.getenv("DB_PASSWORD", "")

ENCODED_USER = quote_plus(DATABASE_USER)
ENCODED_PASSWORD = quote_plus(DATABASE_PASSWORD)

DATABASE_URL = (
    f"mysql+pymysql://{ENCODED_USER}:{ENCODED_PASSWORD}"
    "@172.18.192.1:3306/sql_agent_db"
)

