from fastapi import APIRouter, HTTPException

from app.services.github_commits import fetch_commits
from app.services.summarizer import summarize_commits

router = APIRouter(prefix="/repos", tags=["commits"])


@router.get("/summary")
async def get_summary(access_token: str, repo: str, since: str, until: str):
    """
    Fetches commits for `repo` between `since` and `until`, then returns
    an LLM-generated, human-readable timeline summary.

    Query params (for browser/Postman testing):
      access_token = the GitHub token from Step 2's /auth/github/callback response
      repo         = "owner/name", e.g. "octocat/hello-world"
      since        = "YYYY-MM-DD"
      until        = "YYYY-MM-DD"

    NOTE: passing access_token as a query param is TEMPORARY, for testing
    this pipeline in isolation. Once Step 3 (sessions) exists, this will
    read the token from the logged-in user's session cookie instead —
    nobody will paste a token by hand in the real app.
    """
    try:
        commits = await fetch_commits(access_token, repo, since, until)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    if not commits:
        return {"range": {"since": since, "until": until}, "entries": []}

    summary = summarize_commits(commits)
    return {
        "range": {"since": since, "until": until},
        "entries": [entry.model_dump() for entry in summary.entries],
    }
