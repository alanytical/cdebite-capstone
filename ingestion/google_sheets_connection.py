
import gspread
from google.oauth2.service_account import Credentials


def get_google_sheets_connection():

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets.readonly"
    ]

    credentials = Credentials.from_service_account_file(
        "secrets/service_account.json",
        scopes=scopes
    )

    client = gspread.authorize(credentials)

    return client
