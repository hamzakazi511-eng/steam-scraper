import requests
from bs4 import BeautifulSoup
from pymongo import MongoClient
from dotenv import load_dotenv
from fake_useragent import UserAgent
import time
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"), tls=True, tlsAllowInvalidCertificates=True)
db = client["steam_db"]
collection = db["games"]

ua = UserAgent()

def scrape_steam_page(url):
    headers = {"User-Agent": ua.random}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    games = []

    for item in soup.select(".search_result_row"):
        try:
            name = item.select_one(".title").text.strip()

            release_date = item.select_one(".search_released")
            release_date = release_date.text.strip() if release_date else "Unknown"

            price_elem = item.select_one(".discount_final_price")
            if not price_elem:
                price_elem = item.select_one(".search_price")
            price = price_elem.text.strip() if price_elem else "Free"

            review_elem = item.select_one(".search_review_summary")
            review = review_elem["data-tooltip-html"].split("<br>")[0] if review_elem else "No reviews"

            app_id = item["data-ds-appid"] if item.has_attr("data-ds-appid") else "Unknown"

            game = {
                "app_id": app_id,
                "name": name,
                "release_date": release_date,
                "price": price,
                "review_summary": review,
            }
            games.append(game)
            print(f"Scraped: {name}")

        except Exception as e:
            print(f"Error scraping item: {e}")
            continue

    return games


def scrape_multiple_pages(num_pages=200):
    all_games = []
    for page in range(num_pages):
        try:
            url = f"https://store.steampowered.com/search/?sort_by=Reviews_DESC&category1=998&page={page+1}"
            print(f"\nScraping page {page+1}/{num_pages}...")
            games = scrape_steam_page(url)
            all_games.extend(games)

            if games:
                collection.insert_many(games)
                print(f"Saved {len(games)} games to DB. Total so far: {len(all_games)}")

            time.sleep(2)

        except Exception as e:
            print(f"Error on page {page+1}: {e}")
            time.sleep(5)
            continue

    return all_games


if __name__ == "__main__":
    print("Starting Steam scraper...")
    collection.delete_many({})
    print("Cleared old data.")
    games = scrape_multiple_pages(num_pages=800)
    print(f"\nDone! Total games scraped: {len(games)}")
    client.close()