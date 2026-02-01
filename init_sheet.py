import os
import json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = 'token.json'
SCOPES = ['https://www.googleapis.com/auth/spreadsheets', 'https://www.googleapis.com/auth/drive.file']

def create_deadline_sheet():
    creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    sheets_service = build('sheets', 'v4', credentials=creds)
    
    spreadsheet = {
        'properties': {'title': 'Personal Assistant Deadlines'}
    }
    spreadsheet = sheets_service.spreadsheets().create(body=spreadsheet, fields='spreadsheetId').execute()
    sheet_id = spreadsheet.get('spreadsheetId')
    
    headers = [['Deadline Date', 'Task/Item', 'Status', 'Notes', 'Source Email ID', 'Detected Date']]
    sheets_service.spreadsheets().values().update(
        spreadsheetId=sheet_id, range='Sheet1!A1',
        valueInputOption='RAW', body={'values': headers}).execute()
    
    return sheet_id

if __name__ == '__main__':
    sid = create_deadline_sheet()
    print(f"RESULT_SHEET_ID:{sid}")
