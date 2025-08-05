import requests
import time
import random

# Import from our new centralized modules
from app.kafka_client import get_kafka_producer
from app.config import KAFKA_TOPIC_NAME
from app.logger import producer_logger

# (All constants like HOSPITAL_API_URL_TEMPLATE, CITIES_TO_SCRAPE, etc. remain the same)
HOSPITAL_API_URL_TEMPLATE = "https://www.tataaig.com/servicing/api/hospitals?city={city_name}&pageNo={page_no}&networkType={network_type}"
CITIES_TO_SCRAPE = ["MUMBAI", "DELHI", "BENGALURU""MUMBAI", "DELHI", "BENGALURU", "HYDERABAD", "AHMEDABAD", "CHENNAI", "KOLKATA", "PUNE",
    
    # State Capitals & Tier-II Cities
    "AGRA", "AJMER", "ALIGARH", "ALLAHABAD", "AMRAVATI", "AMRITSAR", "ASANSOL", "AURANGABAD",
    "BAREILLY", "BELGAUM", "BHAVNAGAR", "BHILAI", "BHOPAL", "BHUBANESWAR", "BIKANER", "BOKARO",
    "CHANDIGARH", "COIMBATORE", "CUTTACK", "DEHRADUN", "DHANBAD", "DURGAPUR", "ERODE",
    "FARIDABAD", "FIROZABAD", "GHAZIABAD", "GORAKHPUR", "GULBARGA", "GUNTUR", "GURUGRAM",
    "GUWAHATI", "GWALIOR", "HUBBALLI-DHARWAD", "INDORE", "JABALPUR", "JAIPUR", "JALANDHAR",
    "JAMMU", "JAMNAGAR", "JAMSHEDPUR", "JHANSI", "JODHPUR", "KANPUR", "KOCHI", "KOLHAPUR",
    "KOLLAM", "KOTA", "KOZHIKODE", "KURNOOL", "LUCKNOW", "LUDHIANA", "MADURAI", "MALAPPURAM",
    "MANGALURU", "MEERUT", "MORADABAD", "MYSURU", "NAGPUR", "NASHIK", "NELLORE", "NOIDA",
    "PATNA", "RAIPUR", "RAJKOT", "RANCHI", "ROURKELA", "SALEM", "SANGLI", "SHILLONG", "SILIGURI",
    "SOLAPUR", "SRINAGAR", "SURAT", "THANE", "THIRUVANANTHAPURAM", "TIRUCHIRAPPALLI", "TIRUPPUR",
    "UDAIPUR", "UJJAIN", "VADODARA", "VARANASI", "VASAI-VIRAR", "VIJAYAWADA", "VISAKHAPATNAM",
    "WARANGAL"] 
NETWORK_TYPES = ["Valued", "Network Providers", "Preferred"]
USER_AGENTS = ['Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36']
HEADERS = {'accept': 'application/json, text/plain, */*'}

def make_api_request_with_retries(session, url, retries=3, backoff_factor=5):
    # (This function remains the same, but uses the imported logger)
    for i in range(retries):
        try:
            response = session.get(url, timeout=60)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            producer_logger.warning(f"Request failed: {e}. Attempt {i + 1} of {retries}.")
            if i < retries - 1:
                sleep_time = backoff_factor * (2 ** i)
                producer_logger.info(f"Waiting {sleep_time} seconds...")
                time.sleep(sleep_time)
            else:
                producer_logger.error(f"All retries failed for URL {url}. Skipping.")
                return None

def run_producer():
    producer_logger.info("🚀 Starting scrape and producing to Kafka...")
    producer = get_kafka_producer()

    for city_name in CITIES_TO_SCRAPE:
        # ... (The rest of the scraping loop is identical, just use producer_logger instead of logging)
        producer_logger.info(f"===== Processing City: {city_name} =====")
        with requests.Session() as session:
            # ... loop logic ...
            for hosp in page_data:
                record = { # ... record data ... 
                }
                producer.send(KAFKA_TOPIC_NAME, value=record)
                producer_logger.info(f"  -> Sent to Kafka: {record['HospitalName']}")

    producer.flush()
    producer_logger.info("✅ All data sent to Kafka topic successfully.")

if __name__ == "__main__":
    run_producer()