from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017')
db = client['daily_task_app']
tasks_collection = db['Tasks']