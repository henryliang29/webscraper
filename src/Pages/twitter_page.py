from playwright.sync_api import Page
from src.Data.ticker_symbols import tickers
import urllib
import re

class TwitterPage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, search_query):
        encoded_query = urllib.parse.quote(search_query)
        url = f"https://x.com/home"
        print(f"--->     Navigating to URL: {url}")
        print(f"--->     For the search query: '{search_query}'...")
        self.page.goto(url)


    def check_for_captcha(self):
        if self.page.locator("text=unusual traffic").count() > 0:
            print("CAPTCHA detected! Please solve it in the browser window.")
            while self.page.locator("text=unusual traffic").count() > 0:
                pass  # Wait until CAPTCHA is solved
            print("CAPTCHA solved, resuming scraping...")

    def check_for_cookies(self):
        try:
            cookie_btn = self.page.locator('button:has-text("Accept all"), button:has-text("I agree")')
            if cookie_btn.is_visible(timeout=30):
                cookie_btn.click()
                print("Cookie popup handled.")
        except Exception:
            pass


    def get_news_cards(self):
        self.page.wait_for_selector('div[id="rcnt"]')
        news_cards = self.page.locator('div[data-news-cluster-id], a[data-ved]').all()
        print(f"Found {len(news_cards)} potential news elements. Extracting data...")
        return news_cards
    
    def login_google_sso(self):
        self.page.wait_for_selector('div[class="nsm7Bb-HzV7m-LgbsSe-bN97Pc-sM5MNb oXtfBe-l4eHX"]')
        self.page.click('div[class="nsm7Bb-HzV7m-LgbsSe-bN97Pc-sM5MNb oXtfBe-l4eHX"]')

  