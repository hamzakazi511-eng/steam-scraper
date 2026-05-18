from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"), tls=True, tlsAllowInvalidCertificates=True)
db = client["steam_db"]
collection = db["games"]

def query1_releases_per_year():
    print("\n--- Query 1: Number of game releases per year ---")
    pipeline = [
        {"$match": {"release_year": {"$ne": None}}},
        {"$group": {"_id": "$release_year", "total_releases": {"$sum": 1}}},
        {"$sort": {"_id": 1}}
    ]
    results = list(collection.aggregate(pipeline))
    for r in results:
        print(f"Year {r['_id']}: {r['total_releases']} games")

def query2_top_review_categories():
    print("\n--- Query 2: Count of games by review category ---")
    pipeline = [
        {"$match": {"review_summary": {"$ne": "No reviews", "$exists": True}}},
        {"$group": {"_id": "$review_summary", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}}
    ]
    results = list(collection.aggregate(pipeline))
    for r in results:
        print(f"{r['_id']}: {r['count']} games")

def query3_avg_score_per_year():
    print("\n--- Query 3: Average review score per year (trend analysis) ---")
    pipeline = [
        {"$match": {"release_year": {"$ne": None}, "review_score": {"$ne": 0}}},
        {"$group": {
            "_id": "$release_year",
            "avg_score": {"$avg": "$review_score"},
            "total_games": {"$sum": 1}
        }},
        {"$sort": {"_id": 1}}
    ]
    results = list(collection.aggregate(pipeline))
    for r in results:
        print(f"Year {r['_id']}: avg review score {round(r['avg_score'], 2)} ({r['total_games']} games)")

def query4_best_reviewed_years():
    print("\n--- Query 4: Which years had the most Overwhelmingly Positive games ---")
    pipeline = [
        {"$match": {"review_summary": "Overwhelmingly Positive"}},
        {"$group": {"_id": "$release_year", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10}
    ]
    results = list(collection.aggregate(pipeline))
    for r in results:
        print(f"Year {r['_id']}: {r['count']} overwhelmingly positive games")

def query5_free_vs_paid_per_year():
    print("\n--- Query 5: Free vs Paid games per year ---")
    pipeline = [
        {"$match": {"release_year": {"$ne": None}}},
        {"$group": {
            "_id": {
                "year": "$release_year",
                "type": {"$cond": [{"$eq": ["$price", "Free"]}, "Free", "Paid"]}
            },
            "count": {"$sum": 1}
        }},
        {"$sort": {"_id.year": 1}}
    ]
    results = list(collection.aggregate(pipeline))
    for r in results:
        print(f"Year {r['_id']['year']} - {r['_id']['type']}: {r['count']} games")

if __name__ == "__main__":
    print("Running business objective analysis...")
    query1_releases_per_year()
    query2_top_review_categories()
    query3_avg_score_per_year()
    query4_best_reviewed_years()
    query5_free_vs_paid_per_year()
    print("\nAnalysis complete!")
    client.close()