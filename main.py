import os
import time
import base64
from google.genai import Client, errors
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# --- CONFIGURATION ---
MY_API_KEY = "AIzaSyBQUc0mwfUb9FU-7w6voxiUQpxyauUBmSU"
MODEL_ID = "gemini-2.5-flash-lite" 
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_gmail_service():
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
    return build('gmail', 'v1', credentials=creds)

def get_recent_emails(service, count=5):
    """Fetches the snippet of the last X unread emails."""
    results = service.users().messages().list(userId='me', q='is:unread', maxResults=count).execute()
    messages = results.get('messages', [])
    
    email_data = []
    for msg in messages:
        txt = service.users().messages().get(userId='me', id=msg['id'], format='minimal').execute()
        email_data.append(txt['snippet'])
    return email_data

def main():
    # 1. Initialize Gemini
    client = Client(api_key=MY_API_KEY)
    
    # 2. Initialize Gmail
    print("Accessing Gmail...")
    try:
        gmail_service = get_gmail_service()
        snippets = get_recent_emails(gmail_service)
        
        if not snippets:
            print("No unread emails found.")
            return

        # 3. Create the Prompt
        email_context = "\n".join([f"- {s}" for s in snippets])
        prompt = f"I have the following recent unread emails. Summarize them briefly and tell me if any require urgent action:\n\n{email_context}"

        # 4. Get AI Response
        print("Analyzing emails with Gemini...")
        response = client.models.generate_content(model=MODEL_ID, contents=prompt)
        
        print("\n--- AGENT SUMMARY ---")
        print(response.text)

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()