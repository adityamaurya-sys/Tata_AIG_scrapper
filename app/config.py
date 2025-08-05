import configparser
import os

# Create a config parser instance
config = configparser.ConfigParser()

# Build an absolute path to the config file to ensure it's always found
# This is more robust than using a relative path.
config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.ini')
config.read(config_path)

# --- MongoDB Settings ---
MONGO_HOST = config.get('mongodb', 'host')
MONGO_PORT = config.getint('mongodb', 'port')
MONGO_DATABASE = config.get('mongodb', 'database')
MONGO_COLLECTION = config.get('mongodb', 'collection')

# --- Kafka Settings ---
KAFKA_BOOTSTRAP_SERVERS = config.get('kafka', 'bootstrap_servers')
KAFKA_TOPIC_NAME = config.get('kafka', 'topic_name')

# --- Logging Settings ---
PRODUCER_LOG_FILE = config.get('logging', 'producer_log_file')
CONSUMER_LOG_FILE = config.get('logging', 'consumer_log_file')