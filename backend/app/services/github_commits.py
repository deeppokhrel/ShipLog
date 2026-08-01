import httpx
from typing import List, Dict

GITHUB_API_BASE = "https://api.github.com"


async def fetch_commits(
    access_token: str,
    repo_full_name: str,
    since: str,
    until: str,
) -> List[Dict]:
    """
    Fetches commits for a repo within a date range using GitHub's REST API.

    - repo_full_name: "owner/repo" format, e.g. "octocat/hello-world"
    - since / until: dates as "YYYY-MM-DD"

    GitHub paginates results (100 per page max), so we loop through pages
    until a page comes back empty. Most test repos won't have enough
    commits to hit page 2, but it's cheap to handle correctly now rather
    than silently truncating results later on a bigger repo.
    """
    commits: List[Dict] = []
    page = 1

    async with httpx.AsyncClient() as client:
        while True:
            response = await client.get(
                f"{GITHUB_API_BASE}/repos/{repo_full_name}/commits",
                headers={"Authorization": f"Bearer {access_token}"},
                params={
                    "since": f"{since}T00:00:00Z",
                    "until": f"{until}T23:59:59Z",
                    "per_page": 100,
                    "page": page,
                },
            )

            if response.status_code == 409:
                # 409 = repo exists but has no commits at all (empty repo)
                break
            if response.status_code == 404:
                raise ValueError(f"Repo '{repo_full_name}' not found or not accessible")
            response.raise_for_status()

            page_data = response.json()
            if not page_data:
                break

            for item in page_data:
                commits.append({
                    "sha": item["sha"][:7],
                    "message": item["commit"]["message"].split("\n")[0],  # first line only
                    "author": item["commit"]["author"]["name"],
                    "date": item["commit"]["author"]["date"][:10],  # YYYY-MM-DD
                })

            page += 1

    return commits
