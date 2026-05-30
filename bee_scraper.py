#  Install the Python Requests library:
# `pip install requests`
from http import client
import os
from scrapingbee import ScrapingBeeClient
from dotenv import load_dotenv
import requests
import json

def send_request():
    load_dotenv("config.env")
    ACCESS_TOKEN = os.getenv("beescraper_ACCESS_TOKEN")
    BASE_URL = os.getenv("beescraper_google_BASE_URL")

    ai_summary_rules = "basketball stats for the knicks semi-final game 4"
    ai_paid_or_free_rules = "free"
    ai_target_audience_rules = "sports fans"

    client = ScrapingBeeClient(api_key=ACCESS_TOKEN)

    """ Gets the AI extracted data
    response = requests.get(
        url= 'https://app.scrapingbee.com/api/v1',
        params={
            'api_key': ACCESS_TOKEN,
            'url': 'https://www.scrapingbee.com/',
            'json_response': 'true',
            'ai_extract_rules': '{"summary":ai_summary_rules,"paid_or_free":ai_paid_or_free_rules,"target_audicence":ai_target_audience_rules}'
        },
    )
    """

    response = requests.get(
        url=BASE_URL,
        params={
            'api_key': os.getenv("beescraper_ACCESS_TOKEN"),
            'search': 'Donald Trump',
            'search_type': 'news',
            #'page': '1'
            'date_range': 'past_hour'
        },
    )

    print('Response HTTP Status Code: ', response.status_code)
    #print('Response Body: ', response.text)
    data = response.json()
    #print(json.dumps(data['news_results'], indent=2))

    for i in data['news_results']:
        print("------->" + json.dumps(i, indent=2))
        if i['position'] == 3:
            break
    

    """for i in data['organic_results']:
        print(json.dumps(i, indent=2))"""


    """meta_data = data['meta_data']
    organic_results = data['organic_results'][0]
    print(json.dumps(meta_data, indent=2))"""
       