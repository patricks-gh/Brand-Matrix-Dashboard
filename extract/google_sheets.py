import gspread
from oauth2client.service_account import ServiceAccountCredentials
from typing import List, Dict, Any
from config import GoogleSheetsConfig, setup_logger

logger = setup_logger(__name__)

class GoogleSheetsExtractor:
    SCOPES = ['https://spreadsheets.google.com/feeds','https://www.googleapis.com/auth/drive']

    def __init__(self, config: GoogleSheetsConfig):
        self.config = config
        self.client = None
    
    def _authenticate(self):
        if not self.client:
            creds = ServiceAccountCredentials.from_json_keyfile_name(str(self.config.credentials_path), self.SCOPES)
            self.client = gspread.authorize(creds)
        return self.client

    def extract(self) -> List[Dict[str, Any]]:
        client = self._authenticate()
        spreadsheet = client.open_by_url(self.config.sheet_url)
        sheet = spreadsheet.worksheet(self.config.tab_name)
        records = sheet.get_all_records()
        return records