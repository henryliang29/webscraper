import requests
from datetime import date, datetime, timedelta
import os
#from dotenv import load_dotenv
#from bee_scraper import send_request
from src.Tests.playwright_scraper import scrape_google_news


def main():
    """load_dotenv("config.env")
    ACCESS_TOKEN = os.getenv("tradier_ACCESS_TOKEN")
    BASE_URL = os.getenv("tradier_BASE_URL")

    send_request()"""

    scrape_google_news("Donald Trump TKO")



if '__main__' == __name__:
    main()