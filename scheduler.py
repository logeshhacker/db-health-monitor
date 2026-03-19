# scheduler.py — Auto runs every day at 8 AM

import schedule
import time
from main import run_health_monitor

schedule.every().day.at("08:00").do(run_health_monitor)

print("🕐 Scheduler started!")
print("📅 Runs daily at 08:00 AM")
print("Press Ctrl+C to stop\n")

while True:
    schedule.run_pending()
    time.sleep(60)