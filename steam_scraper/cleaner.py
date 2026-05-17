from pymongo import MongoClient
from dotenv import load_dotenv
import os
import re

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"), tls=True, tlsAllowInvalidCertificates=True)
db = client["steam_db"]
collection = db["games"]

def clean_release_year(date_str):
    if not date_str or date_str == "Unknown":
        return None
    match = re.search(r"\b(19|20)\d{2}\b", date_str)
    if match:
        return int(match.group())
    return None

def get_review_score(review_str):
    scores = {
        "Overwhelmingly Positive": 5,
        "Very Positive": 4,
        "Positive": 3,
        "Mostly Positive": 2,
        "Mixed": 1,
        "Mostly Negative": -1,
        "Negative": -2,
        "Very Negative": -3,
        "Overwhelmingly Negative": -4,
        "No reviews": 0
    }
    if not review_str or review_str == "No reviews":
        return 0
    for key in scores:
        if key.lower() in review_str.lower():
            return scores[key]
    return 0

def clean_all_games():
    games = collection.find({})
    updated = 0
    skipped = 0

    for game in games:
        release_year = clean_release_year(game.get("release_date", ""))
        review_score = get_review_score(game.get("review_summary", ""))

        if release_year is None:
            skipped += 1
            continue

        collection.update_one(
            {"_id": game["_id"]},
            {
                "$set": {
                    "release_year": release_year,
                    "review_score": review_score
                },
                "$unset": {
                    "price_eur": "",
                    "review_cleaned": "",
                    "price_category": "",
                    "era": "",
                    "is_free": ""
                }
            }
        )
        updated += 1

    print(f"Updated: {updated} games")
    print(f"Skipped (no valid year): {skipped} games")

if __name__ == "__main__":
    print("Starting data cleaning...")
    clean_all_games()
    print("Cleaning complete!")
    client.close()