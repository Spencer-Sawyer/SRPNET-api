import requests
from SrpnetApi import *
API_URL = f"{BASE_API_URL}/autopay"

class Autopay:
    session: requests.Session = None
    xsrf_token = None
    account_id = None  # "000000000"

    def autopay_eligible(self, account_id=None):
        if account_id is None:
            account_id = self.account_id
        return self.session.get(url=f"{API_URL}/getiseligible",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()
    def autopay_enrolled(self, account_id=None):
        if account_id is None:
            account_id = self.account_id
        return self.session.get(url=f"{API_URL}/getisenrolled",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()

    def autopay_info_list(self,
                         # account_id=None
                          ):
        # if account_id is None:
        #    account_id = self.account_id
        return self.session.get(url=f"{API_URL}/getautopayinfolist",
                         # params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()

    def autopay_into(self, account_id=None):
        if account_id is None:
            account_id = self.account_id
        return self.session.get(url=f"{API_URL}/getautopayinfo",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()
