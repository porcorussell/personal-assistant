import os
import datetime
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = 'token.json'
SHEET_ID = '1u7Np2fvzGeYc9ZrGF_5FXZjIzk-Cny6yIcvbLjz49as'

def backfill():
    creds = Credentials.from_authorized_user_file(TOKEN_FILE)
    sheets_service = build('sheets', 'v4', credentials=creds)
    
    # Pre-identified data
    deadlines = [
        ['2026-02-02', 'Air Canada Wine Shipment Arrival (Peter Bothmer)', 'Pending', '102 kgs. Receipt needed.', '19c11867c48f8045', '2026-02-01'],
        ['2026-02-02', 'School Weekly Email Review (Feb 2)', 'Pending', 'York Catholic District School Board', '19c1096f52224511', '2026-02-01'],
        ['2026-02-01', 'Ecobee Aux Heat Running > 8h', 'Pending', 'Troubleshoot heat pump thresholds.', '19c112e9dc6b9b52', '2026-02-01'],
        ['2026-02-01', 'DBS Overseas Transfer Confirmation ($2000)', 'Pending', 'Verify against Gemini deposit.', '19c1145de2ce62e7', '2026-02-01'],
        ['2026-02-01', 'Fit For Golf New Year Sale Ending', 'Pending', 'Code: NEWYEAR26', '19c1101ad9472410', '2026-02-01']
    ]
    
    sheets_service.spreadsheets().values().append(
        spreadsheetId=SHEET_ID, range='Sheet1!A2',
        valueInputOption='RAW', body={'values': deadlines}).execute()
    print("Backfill complete.")

if __name__ == '__main__':
    backfill()
