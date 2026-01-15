import os
from pymongo.mongo_client import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

print("DEBUG MONGO_URI =>", MONGO_URI)  # 👈 TEMP DEBUG

if not MONGO_URI:
    raise ValueError("❌ MONGO_URI not found in .env")

client = MongoClient(MONGO_URI)
db = client["banking_db"]
