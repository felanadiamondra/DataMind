
import os
from pathlib import Path

from dotenv import load_dotenv
from supabase import create_client, Client

# Locate backend/.env explicitly
ENV_FILE = Path(__file__).resolve().parents[2] / ".env"

load_dotenv(dotenv_path=ENV_FILE, override=True)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_ROLE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

if not SUPABASE_URL or not SUPABASE_SERVICE_ROLE_KEY:
    raise ValueError(
        f"Missing Supabase environment variables. "
        f"Check your .env file at: {ENV_FILE}"
    )

supabase: Client = create_client(
    SUPABASE_URL.rstrip("/"),
    SUPABASE_SERVICE_ROLE_KEY
)
