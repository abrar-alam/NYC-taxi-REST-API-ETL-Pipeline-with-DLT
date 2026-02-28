import json
import urllib.request
from datetime import datetime

"""This script checks the date range of the API data.
This is not used in the pipeline, but it is a useful tool to check the date range of the API data."""

BASE_URL = "https://us-central1-dlthub-analytics.cloudfunctions.net/data_engineering_zoomcamp_api"
PAGES = range(1, 11)  # pages 1–10
PAGE_SIZE = 1000      # 1000 records per page

def fetch_page(page: int):
    url = f"{BASE_URL}?page={page}&limit={PAGE_SIZE}"
    with urllib.request.urlopen(url, timeout=60) as resp:
        return json.load(resp)

def parse_dt(value: str) -> datetime:
    # API format: "2009-06-14 23:23:00"
    return datetime.strptime(value, "%Y-%m-%d %H:%M:%S")

def main():
    pickup_times = []
    dropoff_times = []

    for page in PAGES:
        data = fetch_page(page)
        if not isinstance(data, list):
            print(f"Page {page}: non-list response of type {type(data)}")
            return

        print(f"Page {page}: {len(data)} rows")

        for row in data:
            pu = row.get("Trip_Pickup_DateTime")
            do = row.get("Trip_Dropoff_DateTime")
            if pu:
                pickup_times.append(parse_dt(pu))
            if do:
                dropoff_times.append(parse_dt(do))

    if not pickup_times or not dropoff_times:
        print("No datetime values found in API data.")
        return

    min_pickup = min(pickup_times)
    max_dropoff = max(dropoff_times)

    print("\n=== API Date Range (pages 1–10) ===")
    print("Min Trip_Pickup_DateTime:", min_pickup)
    print("Max Trip_Dropoff_DateTime:", max_dropoff)

if __name__ == "__main__":
    main()