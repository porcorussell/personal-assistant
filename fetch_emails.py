import os.path
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def get_service():
    creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    return build('gmail', 'v1', credentials=creds)

def get_message_content(service, msg_id):
    try:
        message = service.users().messages().get(userId='me', id=msg_id, format='full').execute()
        payload = message.get('payload')
        headers = payload.get('headers')
        
        subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), 'No Subject')
        sender = next((h['value'] for h in headers if h['name'].lower() == 'from'), 'Unknown Sender')
        date = next((h['value'] for h in headers if h['name'].lower() == 'date'), 'Unknown Date')
        
        body = ""
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    data = part['body'].get('data')
                    if data:
                        body = base64.urlsafe_b64decode(data).decode()
                    break
        else:
            data = payload['body'].get('data')
            if data:
                body = base64.urlsafe_b64decode(data).decode()
                
        return {
            'id': msg_id,
            'subject': subject,
            'sender': sender,
            'date': date,
            'snippet': message.get('snippet'),
            'body': body[:2000] # Truncate for analysis
        }
    except Exception as e:
        print(f"Error getting message {msg_id}: {e}")
        return None

def main():
    service = get_service()
    # Get last 100 messages
    results = service.users().messages().list(userId='me', maxResults=100).execute()
    messages = results.get('messages', [])
    
    print(f"FETCHED_COUNT: {len(messages)}")
    
    for i, msg in enumerate(messages):
        content = get_message_content(service, msg['id'])
        if content:
            print(f"---MESSAGE_START---")
            print(f"ID: {content['id']}")
            print(f"FROM: {content['sender']}")
            print(f"SUBJECT: {content['subject']}")
            print(f"SNIPPET: {content['snippet']}")
            print(f"CONTENT: {content['body']}")
            print(f"---MESSAGE_END---")

if __name__ == '__main__':
    main()
