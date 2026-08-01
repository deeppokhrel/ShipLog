import os
from dotenv import load_dotenv

# Loads variables from .env into the process environment.
# Must run before we read any os.getenv() calls below.
load_dotenv()

GITHUB_CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL")

# Where GitHub redirects the user back to after they approve access.
# Must match EXACTLY what you registered in the GitHub OAuth App settings.
GITHUB_CALLBACK_URL = "http://localhost:8000/auth/github/callback"

# Where we send the user's browser after login succeeds, once the
# frontend exists. Placeholder for now — we'll use this in Step 2c.
FRONTEND_URL = "http://localhost:5173"
