
from google.auth.transport.requests import Request
from google.oauth2.service_account import Credentials

scopes = [
    "https://www.googleapis.com/auth/spreadsheets.readonly"
]

credentials = Credentials.from_service_account_file(
    "secrets/service_account.json",
    scopes=scopes
)

credentials.refresh(Request())

print("Google authentication successful")
