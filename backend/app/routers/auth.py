import httpx
from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse

from app.config import GITHUB_CLIENT_ID, GITHUB_CLIENT_SECRET, GITHUB_CALLBACK_URL

# APIRouter lets us define routes in this file and "plug them in" to the
# main app in main.py, instead of putting every route in one giant file.
router = APIRouter(prefix="/auth/github", tags=["auth"])

GITHUB_AUTHORIZE_URL = "https://github.com/login/oauth/authorize"
GITHUB_TOKEN_URL = "https://github.com/login/oauth/access_token"
GITHUB_USER_API_URL = "https://api.github.com/user"


@router.get("/login")
def github_login():
    """
    Step 1 of the handshake: send the user's browser to GitHub's
    authorization page. We're not calling GitHub's API here — we're
    just building a URL and redirecting the browser to it.
    """
    # 'scope' controls what we're asking permission for.
    # "repo" = access to (private + public) repos.
    # Use "public_repo" instead if you only want to support public repos.
    params = {
        "client_id": GITHUB_CLIENT_ID,
        "redirect_uri": GITHUB_CALLBACK_URL,
        "scope": "repo read:user",
    }
    query_string = "&".join(f"{k}={v}" for k, v in params.items())
    return RedirectResponse(url=f"{GITHUB_AUTHORIZE_URL}?{query_string}")


@router.get("/callback")
async def github_callback(code: str):
    """
    Step 2 of the handshake: GitHub redirects here with a temporary
    'code' after the user approves access. We exchange that code
    (plus our client secret) for a real access token — this exchange
    happens server-to-server, so the secret is never exposed to the browser.
    """
    async with httpx.AsyncClient() as client:
        token_response = await client.post(
            GITHUB_TOKEN_URL,
            data={
                "client_id": GITHUB_CLIENT_ID,
                "client_secret": GITHUB_CLIENT_SECRET,
                "code": code,
                "redirect_uri": GITHUB_CALLBACK_URL,
            },
            headers={"Accept": "application/json"},
        )
        token_data = token_response.json()
        access_token = token_data.get("access_token")

        if not access_token:
            # Most common cause: the 'code' was already used once (GitHub
            # codes are single-use) or the client secret is wrong.
            raise HTTPException(
                status_code=400,
                detail=f"GitHub token exchange failed: {token_data}",
            )

        # Now use the access token to fetch who this user actually is.
        user_response = await client.get(
            GITHUB_USER_API_URL,
            headers={"Authorization": f"Bearer {access_token}"},
        )
        github_user = user_response.json()

    # Step 3 (Step 3 of our plan, not this handshake) will replace this
    # with: save/update the User in the database, issue our own session
    # cookie, then redirect to the frontend. For now, we return the raw
    # data so you can SEE the handshake worked end-to-end.
    return {
        "access_token": access_token,
        "github_user": {
            "id": github_user.get("id"),
            "login": github_user.get("login"),
            "avatar_url": github_user.get("avatar_url"),
        },
    }
