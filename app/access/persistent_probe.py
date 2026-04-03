from pathlib import Path
import traceback
from playwright.sync_api import sync_playwright


BASE_DIR = Path(__file__).resolve().parents[2]

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "persistent_session.log"


def log_event(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(message + "\n")


def run_persistent_brave_probe():
    try:
        with sync_playwright() as p:
            context = p.chromium.launch_persistent_context(
                user_data_dir=r"C:\Users\Shafiq Ahmed Khan\AppData\Local\BraveSoftware\Brave-Browser\User Data",
                executable_path=r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
                headless=False
            )

            page = context.new_page()
            page.goto("https://internshala.com/login")
            page.wait_for_timeout(5000)

            current_url = page.url
            page.screenshot(
                path=str(SCREENSHOT_DIR / "persistent_probe.png")
            )

            cookies = context.cookies()
            cookie_count = len(cookies)

            log_event(
                f"Persistent session opened | URL={current_url} | cookies={cookie_count}"
            )

            context.close()

            return {
                "status": "completed",
                "url": current_url,
                "cookie_count": cookie_count,
                "session_reused": cookie_count > 0
            }

    except Exception as e:
        error_trace = traceback.format_exc()
        log_event(error_trace)

        return {
            "status": "failed",
            "error": str(e)
        }