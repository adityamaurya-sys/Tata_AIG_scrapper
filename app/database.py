from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from app.config import MONGO_HOST, MONGO_PORT, MONGO_DATABASE, MONGO_COLLECTION
from app.logger import consumer_logger

try:
    # Establish a client connection to the MongoDB server
    # serverSelectionTimeoutMS ensures that the client will try to find a
    # server for 5 seconds before timing out.
    client = MongoClient(
        host=MONGO_HOST, 
        port=MONGO_PORT, 
        serverSelectionTimeoutMS=5000
    )
    
    # The ismaster command is a lightweight way to verify the connection.
    client.admin.command('ismaster')
    
    # Get the specific database from the client
    db = client[MONGO_DATABASE]
    
    # Get the specific collection from the database
    hospital_collection = db[MONGO_COLLECTION]
    
    consumer_logger.info("✅ MongoDB connection successful.")
    
except ConnectionFailure as e:
    consumer_logger.error(f"❌ Could not connect to MongoDB: {e}")
    # In a real application, you might want to raise the exception to stop the
    # consumer from starting if it can't connect to the DB.
    raise