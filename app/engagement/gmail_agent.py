import os
from pathlib import Path
from email.mime.text import MIMEText
import base64

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from app.interviewer.state_machine import next_round_question


TOKEN_PATH = "token.json"


def get_gmail_service():
    creds = Credentials.from_authorized_user_file(
        TOKEN_PATH,
        ["https://www.googleapis.com/auth/gmail.modify"]
    )
    return build("gmail", "v1", credentials=creds)


def create_message(to_email: str, subject: str, body: str):
    message = MIMEText(body)
    message["to"] = to_email
    message["subject"] = subject

    raw = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    return {"raw": raw}


def send_interview_round(to_email: str, round_number: int, reply: str = ""):
    service = get_gmail_service()

    question = next_round_question(round_number, reply)

    msg = create_message(
        to_email,
        f"GenoTek AI Agent Interview — Round {round_number}",
        question
    )

    sent = service.users().messages().send(
        userId="me",
        body=msg
    ).execute()

    return {
        "status": "sent",
        "message_id": sent["id"],
        "question": question
    }


def fetch_recent_replies(max_results: int = 5):
    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    return messages