import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = 'token.json'
SHEET_ID = '1u7Np2fvzGeYc9ZrGF_5FXZjIzk-Cny6yIcvbLjz49as'

def update_statuses():
    creds = Credentials.from_authorized_user_file(TOKEN_FILE)
    sheets_service = build('sheets', 'v4', credentials=creds)
    
    # Fetch current data to find matching rows
    result = sheets_service.spreadsheets().values().get(
        spreadsheetId=SHEET_ID, range='Sheet1!A2:B100').execute()
    rows = result.get('values', [])
    
    updates = []
    
    for i, row in enumerate(rows):
        row_num = i + 2
        task_name = row[1] if len(row) > 1 else ""
        
        new_status = None
        if "Wine Shipment" in task_name:
            new_status = "Done"
        elif "Ecobee" in task_name:
            new_status = "Acknowledged"
        elif "DBS Overseas Transfer" in task_name:
            new_status = "Acknowledged"
        elif "Fit For Golf" in task_name:
            new_status = "Not Relevant"
            
        if new_status:
            updates.append({
                'range': f'Sheet1!C{row_num}',
                'values': [[new_status]]
            })

    if updates:
        body = {
            'valueInputOption': 'RAW',
            'data': updates
        }
        sheets_service.spreadsheets().values().batchUpdate(
            spreadsheetId=SHEET_ID, body=body).execute()
        print(f"Updated {len(updates)} statuses.")
    else:
        print("No matches found to update.")

if __name__ == '__main__':
    update_statuses()
