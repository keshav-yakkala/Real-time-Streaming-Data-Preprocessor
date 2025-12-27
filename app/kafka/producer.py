import json
from kafka import KafkaProducer
from app.config import config
from app.logger import get_logger

logger = get_logger(__name__)

class StreamProducer:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=config.KAFKA_BROKERS,
            value_serializer=lambda x: json.dumps(x).encode('utf-8'),
            retries=5,
            acks='all'
        )
        logger.info(f"Connected to Kafka Output Topic: {config.OUTPUT_TOPIC}")

    def send_batch(self, batch: list):
        """Send a batch of processed records to the output topic."""
        for record in batch:
            try:
                self.producer.send(config.OUTPUT_TOPIC, value=record)
            except Exception as e:
                logger.error(f"Failed to send record to Kafka: {e}")
        
        self.producer.flush()

    def close(self):
        self.producer.close()
