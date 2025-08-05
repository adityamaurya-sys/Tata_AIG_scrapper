from pymongo.errors import PyMongoError

# Import directly from our new modules
from app.kafka_client import get_kafka_consumer
from app.database import hospital_collection  # <-- Import the ready-to-use collection
from app.logger import consumer_logger

def run_consumer():
    consumer_logger.info("🚀 Kafka consumer started. Waiting for messages...")
    consumer = get_kafka_consumer()

    for message in consumer:
        hospital_data = message.value
        consumer_logger.info(f"-> Received: {hospital_data.get('HospitalName')}")

        try:
            filter_query = {
                "HospitalName": hospital_data.get("HospitalName"),
                "Address": hospital_data.get("Address"),
            }
            hospital_collection.update_one(filter_query, {"$set": hospital_data}, upsert=True)
            consumer_logger.info(f"   -> Saved/Updated in MongoDB.")

        except PyMongoError as e:
            consumer_logger.error(f"   -> MongoDB Error: {e}")
        except Exception as e:
            consumer_logger.error(f"   -> An unexpected error occurred: {e}")

if __name__ == "__main__":
    run_consumer()