from fastapi import FastAPI, Request
from pydantic import BaseModel
from reviewer.engine import generate_review
import json

app = FastAPI()

class PullRequestPayload(BaseModel):
    action: str
    pull_request: dict
    repository: dict

@app.post("/webhook")
async def github_webhook(payload: PullRequestPayload):
    pr_data = payload.pull_request
    repo = payload.repository
    if payload.action == "opened":
        diff_url = pr_data["diff_url"]
        review = generate_review(diff_url)
        # post_review_to_github(pr_data["comments_url"], review)
        return {"review": review}
    return {"status": "ignored"}
