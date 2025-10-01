from datetime import date

import requests
import datetime
from SrpnetApi import *

API_URL = f"{BASE_API_URL}/usage"

class Usage:
    session: requests.Session = None
    xsrf_token = None
    account_id = None  # "000000000"

    def daily_weather(self,
                      # account_id=None
                      ):
       # if account_id is None:
       #     account_id = self.account_id
        return self.session.get(url=f"{API_URL}/dailyweather",
       #                  params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()
    def hourly_usage_detail(self, account_id=None,begin_date=None,end_date=None):
        if end_date is None:
            end_date = datetime.date.today()
        if begin_date is None:

            begin_date = datetime.date(year=end_date.year -(1 if end_date.month==1 else 0),
                                       month=end_date.month+(-1 if end_date.month!=1 else 11),
                                       day=end_date.day)
        if account_id is None:
            account_id = self.account_id
        return self.session.get(url=f"{API_URL}/hourlydetail",
                         params={"billAccount": account_id,
                                 "beginDate": begin_date,
                                 "endDate": end_date},
                         headers={"x-xsrf-token": self.xsrf_token}).json()

    def daily_usage_detail(self, account_id=None):
        if account_id is None:
           account_id = self.account_id
        return self.session.get(url=f"{API_URL}/dailyusagedetail",
                         params={"billAccount": account_id},
                         headers={"x-xsrf-token": self.xsrf_token}).json()
