from fastapi import FastAPI

from app.orchestration.workflow import process_batch
from app.memory.store import init_db
from app.access.internshala_probe import run_login_probe
from app.interviewer.state_machine import next_round_question
from app.access.persistent_probe import run_persistent_brave_probe

from app.engagement.gmail_agent import (
    send_interview_round,
    fetch_recent_replies
)
from app.integration.scheduler import start_scheduler

from app.memory.supabase_store import (
    save_candidate_memory,
    fetch_candidate_memory
)


app = FastAPI(title="GenoTek Hiring Agent")


@app.on_event("startup")
def startup():
    init_db()
    # start_scheduler()  # enable after Gmail OAuth token setup

@app.get("/run-pipeline")
def run_pipeline():
    df = process_batch(
        "data/applicants_sample.csv",
        "outputs/ranked_candidates.csv"
    )

    return {
        "status": "success",
        "processed": len(df),
        "top_candidate": df.iloc[0]["name"]
    }


@app.get("/access-probe")
def access_probe():
    return run_login_probe(
        "test@example.com",
        "dummy-password"
    )


@app.get("/next-question")
def get_next_question(
    round_number: int = 1,
    reply: str = ""
):
    return {
        "next_question": next_round_question(
            round_number,
            reply
        )
    }


@app.get("/persistent-probe")
def persistent_probe():
    return run_persistent_brave_probe()


@app.get("/send-round")
def send_round(
    email: str,
    round_number: int = 1
):
    return send_interview_round(
        email,
        round_number
    )


@app.get("/fetch-replies")
def fetch_replies():
    return fetch_recent_replies()

@app.get("/save-memory")
def save_memory(
    email: str,
    score: int,
    tier: str,
    latest_round: int,
    latest_reply: str = ""
):
    return save_candidate_memory(
        email,
        score,
        tier,
        latest_round,
        latest_reply
    )


@app.get("/fetch-memory")
def fetch_memory(email: str):
    return fetch_candidate_memory(email)