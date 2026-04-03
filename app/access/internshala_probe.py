from pathlib import Path
import traceback
from playwright.sync_api import sync_playwright


BASE_DIR = Path(__file__).resolve().parents[2]

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "access_failures.log"


def log_failure(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(message + "\n")


def run_login_probe(email: str, password: str):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                headless=False,
                executable_path=r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
            )

            page = browser.new_page()

            page.goto("https://internshala.com/login")
            page.wait_for_timeout(3000)

            page.fill('input[type="email"]', email)
            page.fill('input[type="password"]', password)

            page.screenshot(
                path=str(SCREENSHOT_DIR / "before_submit.png")
            )

            page.click('button[type="submit"]')

            try:
                page.wait_for_timeout(5000)
            except Exception:
                pass

            anti_abuse_detected = False
            evidence = "unknown"

            try:
                popup = page.locator("text=blocked to avoid abuse")
                if popup.count() > 0:
                    anti_abuse_detected = True
                    evidence = "email domain blocked to avoid abuse"
            except Exception:
                pass

            page.screenshot(
                path=str(SCREENSHOT_DIR / "after_submit.png")
            )

            if anti_abuse_detected:
                log_failure(
                    f"Anti-abuse defense triggered: {evidence}"
                )

            browser.close()

            return {
                "status": "completed",
                "anti_abuse_detected": anti_abuse_detected,
                "evidence": evidence,
            }

    except Exception as e:
        error_trace = traceback.format_exc()
        log_failure(error_trace)

        return {
            "status": "failed",
            "error": str(e),
        }