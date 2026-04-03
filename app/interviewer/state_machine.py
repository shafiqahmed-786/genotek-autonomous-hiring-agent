QUESTION_FLOW = {
    1: "Walk me through the first architecture decision you would make for the hiring agent.",
    2: "Why did you choose that over browser session replay or direct request interception?",
    3: "How would your design adapt after observing 100 candidates?",
}



def next_round_question(round_number: int, candidate_reply: str) -> str:
    reply = candidate_reply.lower()

    if "playwright" in reply or "selenium" in reply:
        return "How would you mitigate bot detection and session invalidation?"

    if "embedding" in reply or "similarity" in reply:
        return "How would you tune false positives in AI-cheat detection?"

    return QUESTION_FLOW.get(
        round_number + 1,
        "Final round: what production failure worries you most?"
    )