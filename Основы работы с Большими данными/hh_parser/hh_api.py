# hh_api.py
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning) 
import requests
import time
from datetime import date
from config import API_URL, PER_PAGE, PROFESSIONAL_ROLES, SLEEP


def month_bounds(year, month):
    from calendar import monthrange
    start = date(year, month, 1)
    end = date(year, month, monthrange(year, month)[1])
    return start.isoformat(), end.isoformat()


def load_month_data(year, month, area_id):
    start, end = month_bounds(year, month)
    all_items = []

    for page in range(20):
        params = {
            "professional_role": PROFESSIONAL_ROLES,
            "area": area_id,
            "date_from": f"{start}T00:00:00+03:00",
            "date_to": f"{end}T23:59:59+03:00",
            "per_page": PER_PAGE,
            "page": page
        }

        r = requests.get(API_URL, params=params, timeout=20, verify=False)
        data = r.json()

        items = data.get("items", [])
        all_items.extend(items)

        if page >= data.get("pages", 1) - 1:
            break

        time.sleep(SLEEP)

    return all_items


def extract_salary(item):
    s = item.get("salary")
    if not s or s.get("currency") != "RUR":
        return None
    f, t = s.get("from"), s.get("to")
    if f and t:
        return (f + t) / 2
    return f or t