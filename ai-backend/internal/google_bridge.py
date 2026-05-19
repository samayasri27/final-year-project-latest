import os
import json
import requests
from google.oauth2 import service_account
from googleapiclient.discovery import build

def get_google_creds():
    # Attempt to load from environment or file
    creds_json = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS_JSON")
    if creds_json:
        return service_account.Credentials.from_service_account_info(
            json.loads(creds_json),
            scopes=['https://www.googleapis.com/auth/documents', 'https://www.googleapis.com/auth/spreadsheets']
        )
    
    # Fallback: load from service_account.json file
    try:
        creds_path = os.path.join(os.path.dirname(__file__), "credentials", "service_account.json")
        return service_account.Credentials.from_service_account_file(
            creds_path,
            scopes=['https://www.googleapis.com/auth/documents', 'https://www.googleapis.com/auth/spreadsheets']
        )
    except Exception as e:
        print(f"Failed to load Google credentials: {e}")
        return None

def update_google_doc(doc_id, text):
    creds = get_google_creds()
    if not creds: return False
    try:
        service = build('docs', 'v1', credentials=creds)
        requests = [{'insertText': {'location': {'index': 1}, 'text': text + "\n\n"}}]
        service.documents().batchUpdate(documentId=doc_id, body={'requests': requests}).execute()
        return True
    except Exception as e:
        print(f"Doc Update Error: {e}")
        return False

def update_google_sheet(sheet_id, data_row):
    creds = get_google_creds()
    if not creds: return False
    try:
        service = build('sheets', 'v4', credentials=creds)
        body = {'values': [data_row]}
        service.spreadsheets().values().append(
            spreadsheetId=sheet_id, range="Sheet1!A1",
            valueInputOption="RAW", body=body).execute()
        return True
    except Exception as e:
        print(f"Sheet Update Error: {e}")
        return False
