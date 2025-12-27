import json
from kafka import KafkaConsumer
from app.config import config
from app.logger import get_logger

logger = get_logger(__name__)

class StreamConsumer:
    def __init__(self):
        self.consumer = KafkaConsumer(
            config.INPUT_TOPIC,
            bootstrap_servers=config.KAFKA_BROKERS,
            group_id=config.CONSUMER_GROUP,
            auto_offset_reset='earliest',
            enable_auto_commit=True,
            value_deserializer=lambda x: self._safe_deserialize(x)
        )
        logger.info(f"Connected to Kafka Input Topic: {config.INPUT_TOPIC}")

    def _safe_deserialize(self, x):
        try:
            return json.loads(x.decode('utf-8'))
        except Exception as e:
            logger.error(f"Failed to deserialize message: {e}")
            return None

    def poll_batch(self, batch_size=None):
        """Consume a batch of messages."""
        target_size = batch_size or config.BATCH_SIZE
        batch = []
        
        # We use a timeout to avoid waiting indefinitely if the topic is quiet
        records = self.consumer.poll(timeout_ms=1000, max_records=target_size)
        
        for tp, messages in records.items():
            for msg in messages:
                if msg.value is not None:
                    batch.append(msg.value)
        
        return batch

    def close(self):
        self.consumer.close()
