from dotenv import load_dotenv

from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
import os

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

def write_rows_to_sheet(headers, rows):
    creds = Credentials.from_service_account_file(
        "credentials/sheets_credentials.json", scopes=SCOPES
    )

    service = build("sheets", "v4", credentials=creds)

    spreadsheet_id = os.getenv("SPREADSHEET_ID")

    service.spreadsheets().values().update(
        spreadsheetId=spreadsheet_id,
        range="Sheet1!A1",
        valueInputOption="RAW",
        body={
            "values": [headers] + rows
        }
    ).execute()
