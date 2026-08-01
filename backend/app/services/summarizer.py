from enum import Enum
from typing import List

from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from app.config import GOOGLE_API_KEY


class Category(str, Enum):
    feature = "feature"
    fix = "fix"
    chore = "chore"
    breaking = "breaking"


# These Pydantic models define the EXACT shape we want back from the LLM.
# with_structured_output() (below) forces Gemini to return JSON matching
# this schema, so we never have to regex-parse free text out of a response.
class TimelineEntry(BaseModel):
    date: str = Field(description="Date of the entry, YYYY-MM-DD")
    category: Category
    summary: str = Field(description="One human-readable sentence describing the change")
    commit_shas: List[str] = Field(description="Short SHAs of the commits this entry summarizes")


class TimelineSummary(BaseModel):
    entries: List[TimelineEntry]


PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You are a release notes writer. You will be given a list of raw git "
     "commits (sha, date, author, message). Turn them into a timeline of "
     "human-readable release note entries.\n\n"
     "Rules:\n"
     "- Group related commits into a single entry where it makes sense "
     "(e.g. a feature built across 3 commits becomes 1 entry).\n"
     "- Classify each entry as one of: feature, fix, chore, breaking.\n"
     "- Rewrite terse or technical commit messages into plain English a "
     "non-engineer could understand.\n"
     "- Drop noise: merge commits, 'wip', typo fixes, formatting-only changes.\n"
     "- Every entry must list the commit_shas it summarizes."),
    ("human", "{commits}"),
])

llm = ChatGoogleGenerativeAI(
    # gemini-2.5-flash was retired for new API keys. gemini-flash-lite-latest
    # tracks Google's current cheapest Flash-Lite model automatically, so
    # this doesn't go stale the next time they reshuffle model names.
    # Lower reasoning quality than Pro/Flash, but free-tier eligible and
    # plenty for classifying/summarizing commit messages.
    model="gemini-flash-lite-latest",
    google_api_key=GOOGLE_API_KEY,
    temperature=0,  # low temperature = more consistent, less "creative" summaries
)

# LCEL piping: prompt -> model -> forced into our schema.
chain = PROMPT | llm.with_structured_output(TimelineSummary)


def summarize_commits(commits: List[dict]) -> TimelineSummary:
    """
    Takes the raw commit list from github_commits.fetch_commits() and
    returns a structured TimelineSummary. Skips the LLM call entirely
    if there's nothing to summarize.
    """
    if not commits:
        return TimelineSummary(entries=[])

    commits_text = "\n".join(
        f"- {c['sha']} | {c['date']} | {c['author']}: {c['message']}"
        for c in commits
    )
    return chain.invoke({"commits": commits_text})