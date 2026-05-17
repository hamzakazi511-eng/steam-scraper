from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

uri = os.getenv("MONGO_URI")
print("URI:", uri)

client = MongoClient(uri)
db = client["steam_db"]
db["games"].insert_one({"test": "connection works!"})
print("Connected to MongoDB successfully!")
client.close()