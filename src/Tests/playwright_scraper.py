from playwright.sync_api import sync_playwright
from src.Pages.google_page import GooglePage
from src.Pages.twitter_page import TwitterPage
from src.Data.ticker_symbols import tickers
import time


def scrape_google_news():
    #.\.venv\Scripts\python.exe -m Tests.main

    search_query = "Donald Trump stock"
    #results = []


    with sync_playwright() as p:
        # Launch browser (set headless=True to run in the background)
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        page = context.new_page()

        google_page = GooglePage(page)

        google_page.google_navigate(search_query)

        # 10 minutes in seconds
        timeout_duration = 600 
        # Record the exact starting time
        start_time = time.time()

        while time.time() - start_time < timeout_duration:
            google_page.check_for_captcha()
            google_page.check_for_cookies()

            # Google Search groups individual news articles inside divs with a specific structural role
            # Or looks for anchors pointing outward containing the inner card layout heading components
            # To be resilient across layout updates, we target the distinct anchor link patterns
            page.wait_for_selector('div[id="rcnt"]')
            
            # Select search result card links (Google News search tab links typically have a data-ved attribute)
            # We can narrow it down by extracting parent containers representing news cards
            news_cards = google_page.get_news_cards()

            # Extract data from each news card AND compare snippets with ticker symbols
            google_page.extract_google_newscard_data(news_cards)
            
            """# Compare the extracted snippets with ticker symbols to find potential stock mentions
            google_page.compare_snippet_with_tickers(news_card_data)"""

            
            time.sleep(30) 
            page.reload()

    browser.close()

def scrape_twitter_news():
    
    search_query = "Donald Trump stock"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        page = context.new_page()

        twitter_page = TwitterPage(page)

        twitter_page.navigate(search_query)

        timeout_duration = 600
        start_time = time.time()

        while time.time() - start_time < timeout_duration:
            twitter_page.check_for_captcha()
            twitter_page.check_for_cookies()

            twitter_page.login_google_sso()

            news_cards = twitter_page.get_news_cards()

            # Extract data from each news card AND compare snippets with ticker symbols
            twitter_page.extract_twitter_newscard_data(news_cards)

            time.sleep(30)
            page.reload()

    browser.close()

"""if __name__ == "__main__":
    scrape_google_news()"""
