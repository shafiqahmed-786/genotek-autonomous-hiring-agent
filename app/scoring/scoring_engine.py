import pandas as pd


AI_FINGERPRINTS = [
    "i'd be happy to help",
    "comprehensive overview",
    "rapidly evolving landscape",
    "here's how",
]


def github_score(link: str) -> int:
    if not isinstance(link, str) or not link.strip():
        return -20

    if "empty" in link.lower():
        return -15

    return 15


def answer_quality_score(answer: str) -> int:
    if not isinstance(answer, str) or len(answer.strip()) < 10:
        return -25

    score = min(len(answer.split()) * 2, 30)

    lower_answer = answer.lower()

    for phrase in AI_FINGERPRINTS:
        if phrase in lower_answer:
            score -= 15

    return score


def skill_score(skills: str) -> int:
    if not isinstance(skills, str):
        return 0

    target_skills = ["python", "fastapi", "llm", "sql", "ml", "nlp"]
    found = sum(1 for skill in target_skills if skill in skills.lower())

    return found * 10


def assign_tier(score: int) -> str:
    if score >= 70:
        return "Fast-Track"
    elif score >= 45:
        return "Standard"
    elif score >= 20:
        return "Review"
    else:
        return "Reject"


def score_applicants(input_csv: str, output_csv: str):
    df = pd.read_csv(input_csv)

    scores = []
    tiers = []

    for _, row in df.iterrows():
        total_score = 0
        total_score += github_score(row.get("github"))
        total_score += answer_quality_score(row.get("answer"))
        total_score += skill_score(row.get("skills"))

        scores.append(total_score)
        tiers.append(assign_tier(total_score))

    df["score"] = scores
    df["tier"] = tiers

    df = df.sort_values(by="score", ascending=False)
    df.to_csv(output_csv, index=False)

    return df