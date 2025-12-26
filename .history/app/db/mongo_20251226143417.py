from pymongo import MongoClient
from app.config import MONGO_URI, DATABASE_NAME, TASKS_COLLECTION

client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]
tasks_collection = db[TASKS_COLLECTION]
