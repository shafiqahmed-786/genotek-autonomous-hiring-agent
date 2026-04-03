import os
from dotenv import load_dotenv
from supabase import create_client, Client


load_dotenv()


def get_supabase() -> Client:
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")

    if not url or not url.startswith("https://"):
        raise ValueError(
            "SUPABASE_URL missing or invalid in .env"
        )

    if not key:
        raise ValueError(
            "SUPABASE_KEY missing in .env"
        )

    return create_client(url, key)


def save_candidate_memory(
    email: str,
    score: int,
    tier: str,
    latest_round: int,
    latest_reply: str
):
    supabase = get_supabase()

    payload = {
        "email": email,
        "score": score,
        "tier": tier,
        "latest_round": latest_round,
        "latest_reply": latest_reply
    }

    result = (
        supabase
        .table("candidate_memory")
        .upsert(payload)
        .execute()
    )

    return result.data


def fetch_candidate_memory(email: str):
    supabase = get_supabase()

    result = (
        supabase
        .table("candidate_memory")
        .select("*")
        .eq("email", email)
        .execute()
    )

    return result.data