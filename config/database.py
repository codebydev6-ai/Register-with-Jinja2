from pymongo import MongoClient

client = MongoClient("mongodb+srv://logindb:logindb@cluster0.khjboto.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")

db = client["user"]

collection_name = db["user_collection"]