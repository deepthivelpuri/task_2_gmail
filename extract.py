
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import os
import json
import base64


SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def connect_to_gmail():
    BASE_DIR = os.path.dirname(os.path.dirname(__file__))
    CONFIG_DIR = os.path.join(BASE_DIR, 'config')
    token_path = os.path.join(CONFIG_DIR, 'token.json')

    if not os.path.exists(token_path):
        raise FileNotFoundError("token.json not found. Please run generate_token.py first.")

    with open(token_path, 'r') as f:
        token_data = json.load(f)

    creds = Credentials.from_authorized_user_info(token_data, SCOPES)
    service = build('gmail', 'v1', credentials=creds)
    print("Connected to Gmail API")
    return service

def extract():
    pass