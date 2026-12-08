# exercises/background-tasks/app/routers/reports.py
# L9 — Report and notification endpoints with background tasks

import time
import uuid

# Import APIRouter, BackgroundTasks from fastapi
# Import status for HTTP status codes
from fastapi import APIRouter, BackgroundTasks, HTTPException, status

reports_router = APIRouter()
notifications_router = APIRouter()

# In-memory store for report statuses
# Key: report_id (str), Value: dict with status and result
report_store: dict[str, dict] = {}


# ── Background task functions ─────────────────────────────────────────────────
# These are regular Python functions, not endpoints.
# FastAPI runs them in a thread pool after the response has been sent.

# Implement generate_report(report_id, report_type, rows)
# 1. Update report_store[report_id] = {"status": "processing", ...}
# 2. time.sleep(2) to simulate work
# 3. Update store to {"status": "complete", "result": {...}}
def generate_report(report_id: str, report_type: str, rows: int) -> None:
    """
    Simulates a long-running report generation task.
    """
    report_store[report_id]["status"] = "processing"
    print(f"Report {report_id} is processing")
    time.sleep(2)
    report_store[report_id]["status"] = "complete"
    report_store[report_id]["result"] = {"report_type": report_type, "rows_processed": rows}
    print(f"Report {report_id} is complete")


# Implement send_notification(recipient, message)
# 1. time.sleep(1) — simulate email/SMS sending
# 2. Print a confirmation (or store in a log dict)
def send_notification(recipient: str, message: str) -> None:
    """Simulates sending a notification (email/SMS) in the background."""
    time.sleep(1)
    print(f"Notification sent to {recipient}: {message}")


# ── Endpoints ──────────────────────────────────────────────────────────────────

# POST /reports — kick off background report generation
# Accept query parameters report_type (str) and rows (int, default 100)
# Key concept: BackgroundTasks is injected by FastAPI.
# Call background_tasks.add_task(fn, arg1, arg2) to schedule work.
# The endpoint returns IMMEDIATELY — the response goes back to the client
# while the background task runs.
@reports_router.post("/")
def create_report(background_tasks: BackgroundTasks, report_type: str = "sales", rows: int = 100):
    """
    Kicks off report generation and returns immediately with a report_id and status.
    """
    report_id = str(uuid.uuid4())  # Provided ID generation, not an assignment task.
    report_store[report_id] = {"status": "pending"}
    background_tasks.add_task(generate_report, report_id, report_type, rows)
    return {"report_id": report_id, "status": "pending"}



# GET /reports/{report_id} — check report status
@reports_router.get("/{report_id}")
def get_report_status(report_id: str):
    """
    Returns the current status of a report: pending, processing, or complete.
    """
    existing_report = report_store.get(report_id)
    if not existing_report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found",
        )
    return existing_report


# POST /notifications — send a notification in the background
@notifications_router.post("/")
def send_notification_endpoint(
    background_tasks: BackgroundTasks,
    recipient: str = "user@example.com",
    message: str = "Hello!",
):
    """
    Queues a notification to be sent in the background.
    """
    background_tasks.add_task(send_notification, recipient, message)
    return {"status": "queued"}