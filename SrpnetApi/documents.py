import requests
from SrpnetApi import *

API_URL = f"{BASE_API_URL}/documents"

class Documents:
    session: requests.Session = None
    xsrf_token = None
    account_id = None  # "000000000"

    def energy_scorecard_links(self, account_id=None):
        if account_id is None:
            account_id = self.account_id
        return self.session.get(url=f"{API_URL}/energyscorecardlinks",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()
    def community_solar_link(self, account_id=None):
        if account_id is None:
            account_id = self.account_id
        return self.session.get(url=f"{API_URL}/communitysolarlink",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()

    def ebill_list(self, account_id=None):
        if account_id is None:
           account_id = self.account_id
        return self.session.get(url=f"{API_URL}/eBillList",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()

    def energy_scorecard_faq_link(self, # account_id=None
                                  ):
        # if account_id is None:
        #     account_id = self.account_id
        return self.session.get(url=f"{API_URL}/energyscorecardfaqlink",
                        #  params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()

    def usage_history_link(self,account_id=None):
        if account_id is None:
           account_id = self.account_id
        return self.session.get(url=f"{API_URL}/usagehistorylink",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()

    def credit_history_link(self, account_id=None):
        if account_id is None:
            account_id = self.account_id
        return self.session.get(url=f"{API_URL}/credithistorylink",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()