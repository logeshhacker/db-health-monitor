# main.py — Orchestrator, runs everything

from health_checks import run_all_checks
from report_generator import generate_report
from email_alert import send_alert
from config import THRESHOLDS

def run_health_monitor():
    print("\n" + "="*50)
    print("  DB HEALTH MONITOR — STARTING")
    print("="*50)

    # Step 1: Run all checks
    results = run_all_checks()

    # Step 2: Generate Excel report
    report_file = generate_report(results)

    # Step 3: Check thresholds
    open_count  = len(results['open_incidents'])
    failed_count = len(results['failed_jobs'])

    if open_count  > THRESHOLDS['max_open_incidents'] or \
       failed_count > THRESHOLDS['max_failed_jobs']:
        print("⚠️  Threshold breached!")
        print("📧 Email alert skipped — configure Gmail later")
    else:
        print("✅ All within threshold. No alert needed.")

    print("\n✅ Health monitor run complete!")
    print("="*50 + "\n")

if __name__ == "__main__":
    run_health_monitor()
