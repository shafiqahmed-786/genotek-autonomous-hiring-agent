import pandas as pd
from app.scoring.scoring_engine import score_applicants
from app.memory.store import log_candidate


def process_batch(input_csv: str, output_csv: str):
    df = score_applicants(input_csv, output_csv)

    for _, row in df.iterrows():
        log_candidate(
            row["email"],
            int(row["score"]),
            row["tier"],
            0,
        )

    return df