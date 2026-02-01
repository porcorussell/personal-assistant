import os
import json
from google.oauth2 import service_account
from googleapiclient.discovery import build

# We'll use the service account from the wsb-tracker project as it has Sheets/Drive access
SERVICE_ACCOUNT_FILE = '../wsb-tracker/service-account.json'
SCOPES = ['https://www.googleapis.com/auth/spreadsheets', 'https://www.googleapis.com/auth/drive']

def create_deadline_sheet():
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES)
    
    sheets_service = build('sheets', 'v4', credentials=creds)
    drive_service = build('drive', 'v3', credentials=creds)
    
    # Create the spreadsheet
    spreadsheet = {
        'properties': {
            'title': 'Personal Assistant Deadlines'
        }
    }
    spreadsheet = sheets_service.spreadsheets().create(body=spreadsheet, fields='spreadsheetId').execute()
    sheet_id = spreadsheet.get('spreadsheetId')
    
    # Initialize headers
    values = [
        ['Deadline Date', 'Task/Item', 'Status', 'Notes', 'Source Email ID', 'Detected Date']
    ]
    body = {
        'values': values
    }
    sheets_service.spreadsheets().values().update(
        spreadsheetId=sheet_id, range='Sheet1!A1',
        valueInputOption='RAW', body=body).execute()
    
    # Permissions: Make it accessible to the human user if we had their email, 
    # but for now, the agent can manage it.
    
    print(f"SHEET_ID: {sheet_id}")
    return sheet_id

if __name__ == '__main__':
    create_deadline_sheet()
