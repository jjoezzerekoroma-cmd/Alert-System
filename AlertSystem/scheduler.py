

from croniter import croniter
from datetime import datetime
import subprocess
import sys
import time
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
ALERT_ENGINE = BASE_DIR / "alert_engine.py"
CRON_EXPRESSION = "*/15 * * * *"


def get_next_run(cron_expression):
    """Calculate the next scheduled run time."""
    return croniter(cron_expression, datetime.now()).get_next(datetime)


def run_balance_check():
    """Run the existing alert engine without changing its code."""
    print("\n========== MERCHANT BALANCE CHECK ==========")
    print("Started:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    result = subprocess.run(
        [sys.executable, str(ALERT_ENGINE)],
        cwd=str(BASE_DIR),
        check=False
    )

    if result.returncode != 0:
        print("Alert engine exited with an error.")

    print("Finished:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    print("Alert Scheduler")
    print("Schedule:", CRON_EXPRESSION)
    print("Checks run every 15 minutes. Keep this terminal open.")

    while True:
        next_run = get_next_run(CRON_EXPRESSION)
        print("Next balance check:", next_run.strftime("%Y-%m-%d %H:%M:%S"))

        seconds_to_wait = (next_run - datetime.now()).total_seconds()
        time.sleep(max(0, seconds_to_wait))

        run_balance_check()
