import os
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Configuration
SERVICE_ACCOUNT_FILE = 'service-account.json'
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def test_gmail_connection():
    try:
        # Load credentials
        creds = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPES)
        
        # Build Gmail service
        # Note: For service accounts, you often need to delegate authority (Subject)
        # to a real user email unless you're just accessing service account mail (rarely used).
        # But let's check if the basic build works first.
        service = build('gmail', 'v1', credentials=creds)
        
        print("✅ Gmail service built successfully.")
        
        # Attempt to list labels for 'me' (the service account itself)
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])

        if not labels:
            print('No labels found.')
        else:
            print('Labels:')
            for label in labels:
                print(f"- {label['name']}")
                
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == '__main__':
    test_gmail_connection()
