import requests
from datetime import date, datetime, timedelta
import os
from dotenv import load_dotenv
from bee_scraper import send_request


def main():
    load_dotenv("config.env")
    ACCESS_TOKEN = os.getenv("tradier_ACCESS_TOKEN")
    BASE_URL = os.getenv("tradier_BASE_URL")

    send_request()



if '__main__' == __name__:
    main()