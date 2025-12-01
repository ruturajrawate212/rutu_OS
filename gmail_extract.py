from __future__ import print_function
import os.path
import base64
import re
import pandas as pd
import unicodedata
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from bs4 import BeautifulSoup  # pip install beautifulsoup4
from tqdm import tqdm  # pip install tqdm

# Gmail API scope
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def authenticate_gmail():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return creds

def clean_text(text):
    """Remove control chars, extra spaces, emojis, and normalize."""
    text = unicodedata.normalize("NFKD", text)  # normalize accents
    text = re.sub(r'http\S+', '', text)  # remove URLs
    text = re.sub(r'[\x00-\x1F\x7F-\x9F]', '', text)  # remove control chars
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)  # remove non-ASCII symbols
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_body(payload):
    """Recursively extract plain text from MIME parts."""
    if payload.get('mimeType') == 'text/plain' and 'data' in payload.get('body', {}):
        decoded = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8', errors='ignore')
        return decoded
    elif payload.get('mimeType') == 'text/html' and 'data' in payload.get('body', {}):
        decoded = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8', errors='ignore')
        soup = BeautifulSoup(decoded, 'html.parser')
        return soup.get_text()
    elif 'parts' in payload:
        return " ".join(extract_body(part) for part in payload['parts'] if part)
    return ""

def fetch_emails(service, limit=700):
    emails_data = []
    page_token = None

    with tqdm(total=limit, desc="Fetching emails") as pbar:
        while len(emails_data) < limit:
            results = service.users().messages().list(
                userId='me',
                maxResults=min(100, limit - len(emails_data)),
                pageToken=page_token
            ).execute()

            messages = results.get('messages', [])
            if not messages:
                break

            for msg in messages:
                msg_data = service.users().messages().get(
                    userId='me',
                    id=msg['id'],
                    format='full'
                ).execute()

                headers = {h['name']: h['value'] for h in msg_data['payload']['headers']}
                subject = clean_text(headers.get('Subject', ''))
                from_email = clean_text(headers.get('From', ''))
                date = clean_text(headers.get('Date', ''))

                body = clean_text(extract_body(msg_data['payload']))

                # Only append if data is valid
                if subject and body and len(body.split()) > 3:
                    emails_data.append({
                        'Date': date,
                        'From': from_email,
                        'Subject': subject,
                        'Body': body
                    })
                    pbar.update(1)

                if len(emails_data) >= limit:
                    break

            page_token = results.get('nextPageToken')
            if not page_token:
                break

    return emails_data

if __name__ == '__main__':
    creds = authenticate_gmail()
    service = build('gmail', 'v1', credentials=creds)

    print("Fetching up to 700 clean emails...")
    data = fetch_emails(service, limit=700)

    print(f"Total clean emails fetched: {len(data)}")
    df = pd.DataFrame(data)
    df.to_csv('emailsk.csv', index=False, encoding='utf-8')
    print("✅ Saved clean CSV to emails_clean.csv")
