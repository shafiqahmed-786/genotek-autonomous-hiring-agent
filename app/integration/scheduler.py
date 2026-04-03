from apscheduler.schedulers.background import BackgroundScheduler
from app.engagement.gmail_agent import fetch_recent_replies


scheduler = BackgroundScheduler()


def check_replies_job():
    replies = fetch_recent_replies(5)
    print("Fetched replies:", replies)


def start_scheduler():
    scheduler.add_job(
        check_replies_job,
        "interval",
        minutes=5,
        id="gmail_reply_checker",
        replace_existing=True
    )
    scheduler.start()