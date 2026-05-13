import time
import random
import requests
from bs4 import BeautifulSoup
from scraper.config import HEADERS
def safe_text(element):

    if element:
        return element.get_text(strip=True)

    return "N/A"
def random_delay(min_time=1, max_time=2):

    time.sleep(
        random.uniform(min_time, max_time)
    )
def get_soup(url):

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=15
    )

    response.raise_for_status()

    content_type = response.headers.get(
        "content-type",
        ""
    )

    if "text/html" not in content_type:

        print(f"Skipped Non-HTML: {url}")

        return None

    return BeautifulSoup(
        response.text,
        "html.parser"
    )