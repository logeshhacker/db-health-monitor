# report_generator.py — Builds Excel report

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment
from datetime import datetime
import os

# ── Colors ──────────────────────────────
RED    = PatternFill(start_color="FF4444", end_color="FF4444", fill_type="solid")
YELLOW = PatternFill(start_color="FFD700", end_color="FFD700", fill_type="solid")
GREEN  = PatternFill(start_color="90EE90", end_color="90EE90", fill_type="solid")
BLUE   = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
WHITE_FONT = Font(color="FFFFFF", bold=True)
BOLD       = Font(bold=True)

def add_sheet(wb, sheet_name, df, alert_color):
    """Add a dataframe as formatted sheet"""
    ws = wb.create_sheet(title=sheet_name)

    # Write header row
    for col_num, col_name in enumerate(df.columns, 1):
        cell = ws.cell(row=1, column=col_num, value=col_name)
        cell.fill = BLUE
        cell.font = WHITE_FONT
        cell.alignment = Alignment(horizontal='center')

    # Write data rows
    for row_num, row_data in enumerate(df.values, 2):
        for col_num, value in enumerate(row_data, 1):
            cell = ws.cell(row=row_num, column=col_num, value=str(value))
            cell.fill = alert_color

    # Auto adjust column widths
    for col in ws.columns:
        max_len = max(len(str(cell.value or '')) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = max_len + 5

    return ws

def generate_report(check_results):
    """Generate full Excel health report"""
    wb = Workbook()
    wb.remove(wb.active)

    timestamp   = datetime.now().strftime("%Y-%m-%d %H:%M")
    report_date = datetime.now().strftime("%Y%m%d_%H%M")

    # ── Sheet 1: Summary ────────────────
    ws_summary = wb.create_sheet(title="Summary")
    summary_data = [
        ["DB Health Check Report", ""],
        ["Generated At", timestamp],
        ["Database", "health_monitor_db"],
        ["", ""],
        ["Check", "Status"],
        ["Open Incidents",
         "ALERT" if len(check_results['open_incidents']) > 0 else "OK"],
        ["Failed Jobs",
         "ALERT" if len(check_results['failed_jobs']) > 0 else "OK"],
        ["Data Quality Issues",
         "WARNING" if len(check_results['data_quality']) > 0 else "OK"],
        ["Tables Monitored",
         str(len(check_results['table_summary']))],
    ]
    for row in summary_data:
        ws_summary.append(row)
    ws_summary.column_dimensions['A'].width = 30
    ws_summary.column_dimensions['B'].width = 20

    # ── Sheet 2: Open Incidents (RED) ───
    if not check_results['open_incidents'].empty:
        add_sheet(wb, "Open Incidents",
                  check_results['open_incidents'], RED)

    # ── Sheet 3: Failed Jobs (RED) ──────
    if not check_results['failed_jobs'].empty:
        add_sheet(wb, "Failed Jobs",
                  check_results['failed_jobs'], RED)

    # ── Sheet 4: Data Quality (YELLOW) ──
    if not check_results['data_quality'].empty:
        add_sheet(wb, "Data Quality",
                  check_results['data_quality'], YELLOW)

    # ── Sheet 5: Table Summary (GREEN) ──
    add_sheet(wb, "Table Summary",
              check_results['table_summary'], GREEN)

    # ── Save report ─────────────────────
    os.makedirs("reports", exist_ok=True)
    filename = f"reports/DB_Health_Report_{report_date}.xlsx"
    wb.save(filename)
    print(f"📊 Report saved: {filename}")
    return filename

# Test when file runs directly
if __name__ == "__main__":
    from health_checks import run_all_checks
    results = run_all_checks()
    generate_report(results)