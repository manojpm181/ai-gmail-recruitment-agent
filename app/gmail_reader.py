import base64
import os
from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def read_application_emails():
    creds = Credentials.from_service_account_file(
        "credentials/gmail_credentials.json", scopes=SCOPES
    )

    service = build("gmail", "v1", credentials=creds)

    results = service.users().messages().list(
        userId="me", q="resume OR application"
    ).execute()

    messages = results.get("messages", [])
    applications = []

    for msg in messages[:3]:  # limit for demo
        message = service.users().messages().get(
            userId="me", id=msg["id"]
        ).execute()

        payload = message["payload"]
        body = ""

        if "data" in payload["body"]:
            body = base64.urlsafe_b64decode(
                payload["body"]["data"]
            ).decode("utf-8")

        applications.append({
            "body": body,
            "resume_path": "data/sample_resume.txt"
        })

    return applications
