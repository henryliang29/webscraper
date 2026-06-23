from playwright.sync_api import Page
from src.Data.ticker_symbols import tickers
import urllib
import re

class GooglePage:
    def __init__(self, page: Page):
        self.page = page
    
    def google_navigate(self, search_query):
        encoded_query = urllib.parse.quote(search_query)
        url = f"https://www.google.com/search?q={encoded_query}&tbm=nws&hl=en&gl=US&tbs=qdr:d"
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
    

    def extract_google_newscard_data(self, news_cards):
        #results = []

        i = 1
        for card in news_cards:
            try:
                # Find the headline link inside the news block
                link_element = card.locator('a[data-ved]').first
                if link_element.count() == 0:
                    continue
                    
                link = link_element.get_attribute('href')
                
                # Extract the Headline text (usually inside a div with role="heading")
                title_element = card.locator('div[role="heading"]').first
                title = title_element.inner_text() if title_element.count() > 0 else "No Title Found"
                
                # Extract source platform name 
                # (Google places this in a span inside the card header layout)
                source_element = card.locator('span').first
                source = source_element.inner_text() if source_element.count() > 0 else "Unknown Source"
                
                # Extract snippet brief description
                snippet_element = card.locator('div[class="UqSP2b HSSq5c"]').first
                snippet = snippet_element.inner_text() if snippet_element.count() > 0 else "No Snippet Available"
                
                # Extract time elapsed indicator (e.g. "2 hours ago")
                time_element = card.locator('span:has-text("ago"), span:has-text("hours"), span:has-text("day")').first
                time_text = time_element.inner_text() if time_element.count() > 0 else "Unknown Date"

                """results.append({
                    "iteration" : i,
                    "link": link,
                    "title": title,
                    "source": source,
                    "snippet": snippet,
                    "time": time_text,
                })"""

                #print(f" [{i}] {link}")
                print(f"\n[{i}] Title: {title}")
                print(f"    Source: {source} | Time: {time_text}")
                #print(f"    URL: {link}")
                print(f"    Summary: {snippet}")
                
                matches = [stock_substring for stock_substring in tickers if re.search(rf"(?:\b|:){re.escape(stock_substring)}\b", snippet)]
                for match in matches:
                    print(f"    ---> Potential Stock Match found: {match}")


            except Exception:
                continue
            if( i >= 3):
                break
            else:
                i = i + 1
    
        #return results
    
    def compare_snippet_with_tickers(self, news_card_data):
        for card_data in news_card_data:
            snippet = card_data["snippet"]
            

            
        
