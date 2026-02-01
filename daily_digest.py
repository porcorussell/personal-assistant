import os
import datetime
import requests
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

# Configuration
TOKEN_FILE = os.path.join(os.path.dirname(__file__), 'token.json')
SHEET_ID = '1u7Np2fvzGeYc9ZrGF_5FXZjIzk-Cny6yIcvbLjz49as'
GATEWAY_URL = "http://127.0.0.1:18789/v1/message"
GATEWAY_TOKEN = os.getenv("CLAWDBOT_GATEWAY_TOKEN")
TARGET_CHAT_ID = "833307110" # Russell Personal

def get_deadlines():
    creds = Credentials.from_authorized_user_file(TOKEN_FILE)
    sheets_service = build('sheets', 'v4', credentials=creds)
    
    result = sheets_service.spreadsheets().values().get(
        spreadsheetId=SHEET_ID, range='Sheet1!A2:D100').execute()
    rows = result.get('values', [])
    
    pending = [r for r in rows if len(r) > 2 and r[2] == 'Pending']
    return pending

def notify(deadlines):
    if not deadlines:
        message = "✊ **Daily Deadline Digest**\n\nNo pending deadlines today! Enjoy your morning."
    else:
        message = "✊ **Daily Deadline Digest**\n\nHere are your pending items:\n"
        for d in deadlines:
            date, task = d[0], d[1]
            notes = d[3] if len(d) > 3 else ""
            message += f"\n📅 **{date}** - {task}\n   _{notes}_\n"
    
    print(f"Sending to {TARGET_CHAT_ID}: {message}")
    if GATEWAY_TOKEN:
        requests.post(GATEWAY_URL, json={"message": message, "to": f"telegram:{TARGET_CHAT_ID}"}, headers={"Authorization": f"Bearer {GATEWAY_TOKEN}"})

if __name__ == '__main__':
    # Logic to also scan new emails could be added here later
    pending = get_deadlines()
    notify(pending)
