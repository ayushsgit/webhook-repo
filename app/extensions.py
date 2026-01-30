import os
from pymongo import MongoClient

# Setup MongoDB here
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client['techstax_assignment']
events_collection = db['events']
