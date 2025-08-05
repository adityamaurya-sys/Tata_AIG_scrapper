import json
from kafka import KafkaProducer, KafkaConsumer
from app.config import KAFKA_BOOTSTRAP_SERVERS, KAFKA_TOPIC_NAME

def get_kafka_producer():
    """
    Creates and returns a Kafka producer instance.
    Configured to serialize dictionary values to JSON.
    """
    return KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS.split(','),
        value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        # Add a retry mechanism for robustness
        retries=5
    )

def get_kafka_consumer():
    """
    Creates and returns a Kafka consumer instance.
    Configured to deserialize JSON values back to a dictionary.
    """
    return KafkaConsumer(
        KAFKA_TOPIC_NAME,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS.split(','),
        auto_offset_reset='earliest', # Start reading from the beginning of the topic
        value_deserializer=lambda x: json.loads(x.decode('utf-8')),
        group_id='hospital-scraper-group' # Assign a group ID for the consumer
    )