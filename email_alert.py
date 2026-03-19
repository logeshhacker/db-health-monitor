# email_alert.py — Sends email with report attached

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
from config import EMAIL_CONFIG

def send_alert(report_path, check_results):
    """Send email alert with Excel report attached"""

    # Build summary numbers
    open_inc   = len(check_results['open_incidents'])
    failed_jobs = len(check_results['failed_jobs'])
    data_issues = len(check_results['data_quality'])

    # Email subject
    subject = f"DB Health Alert — {datetime.now().strftime('%Y-%m-%d')}"

    # Email body
    body = f"""
Database Health Check Report
=============================
Generated : {datetime.now().strftime('%Y-%m-%d %H:%M')}

ALERTS SUMMARY:
---------------
Open Incidents  : {open_inc}
Failed Jobs     : {failed_jobs}
Data Issues     : {data_issues}

Please review the attached Excel report.

This is an automated alert from DB Health Monitor.
    """

    # Setup email
    msg = MIMEMultipart()
    msg['From']    = EMAIL_CONFIG['sender']
    msg['To']      = EMAIL_CONFIG['receiver']
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    # Attach Excel file
    with open(report_path, 'rb') as f:
        attach = MIMEBase('application', 'octet-stream')
        attach.set_payload(f.read())
        encoders.encode_base64(attach)
        attach.add_header(
            'Content-Disposition',
            f'attachment; filename={report_path.split("/")[-1]}'
        )
        msg.attach(attach)

    # Send via Gmail
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(
            EMAIL_CONFIG['sender'],
            EMAIL_CONFIG['password']
        )
        server.sendmail(
            EMAIL_CONFIG['sender'],
            EMAIL_CONFIG['receiver'],
            msg.as_string()
        )
        server.quit()
        print("📧 Email alert sent successfully!")
    except Exception as e:
        print(f"❌ Email failed: {e}")