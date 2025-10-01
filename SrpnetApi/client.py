import datetime
import requests
from SrpnetApi import accounts, autopay
from SrpnetApi import *
API_URL = f"{BASE_API_URL}/login"
class Client(accounts.Account, autopay.Autopay):
    def __init__(self,username, password, account_id=None):
        if account_id:
            if type(account_id) is str:
                self.account_id = account_id.replace('-','') # "000000000" not "000-000-000"
            else:
                self.account_id = str(account_id)
        else:
            self.account_id = None

        self.session = requests.Session()
        self.username = username
        self.password = password
        self.xsrf_token = None
        self.session_active = self.start_session()
        self.profile = None
        self.accounts = None

        if self.account_id is None:
            # if no account ID is given use get_all_accounts to find the default account
            self.get_all_accounts()

    def start_session(self):
        response = self.session.post(
            url=f"{API_URL}/authorize",
            data={"username": self.username, "password": self.password},
        )
        if not response.json()["message"] == "Log in successful.":
            return False
        return self.validate()

    def validate(self):
        response = self.session.get(f"{API_URL}/antiforgerytoken")
        if 401 == response.status_code:
            self.session_active = False
            return False
        self.xsrf_token = response.json()["xsrfToken"]
        return self.xsrf_token is not None

    def get_profile(self):
        self.profile = self.session.get(f"{API_URL}/profile")
        return self.profile
