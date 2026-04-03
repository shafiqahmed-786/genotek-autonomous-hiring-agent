from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")


def similarity_score(text1: str, text2: str) -> float:
    emb = model.encode([text1, text2])
    score = cosine_similarity([emb[0]], [emb[1]])[0][0]
    return float(score)



def ai_suspicion(response: str, ideal_llm_response: str) -> dict:
    sim = similarity_score(response, ideal_llm_response)

    return {
        "similarity": round(sim, 3),
        "flagged": sim > 0.80,
        "reason": "High semantic similarity with baseline LLM output"
        if sim > 0.80
        else "Low similarity"
    }



def timing_strike(response_time_minutes: int) -> bool:
    return response_time_minutes < 3



def total_strikes(ai_flag: bool, timing_flag: bool) -> int:
    return int(ai_flag) + int(timing_flag)