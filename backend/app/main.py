from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, commits

# This is the FastAPI application instance. Everything — routes, middleware,
# startup logic — attaches to this one object.
app = FastAPI(title="Changelog Whisperer API")

# Every route defined in app/routers/auth.py (prefixed with /auth/github)
# is now part of this app.
app.include_router(auth.router)
app.include_router(commits.router)

# CORS = Cross-Origin Resource Sharing.
# Your React app will run on a different origin (e.g. http://localhost:5173)
# than this backend (e.g. http://localhost:8000). By default, browsers block
# JavaScript from calling an API on a different origin unless that API
# explicitly allows it — this middleware is what grants that permission.
origins = [
    "http://localhost:5173",  # Vite's default dev server port
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,   # required later for cookie-based auth
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    """
    Simple endpoint to confirm the server is up and responding.
    No auth, no database — just proves the process is alive.
    """
    return {"status": "ok"}
