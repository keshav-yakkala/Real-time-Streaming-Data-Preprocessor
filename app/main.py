import sys
import signal
import time
from app.config import config
from app.logger import get_logger
from app.kafka.consumer import StreamConsumer
from app.kafka.producer import StreamProducer
from app.processing.schema import SchemaValidator
from app.processing.processor import DataProcessor

logger = get_logger(__name__)

class StreamingService:
    def __init__(self, max_retries=10, retry_delay=5):
        self.running = True
        self.consumer = None
        self.producer = None
        
        logger.info("Initializing Real-time Streaming Preprocessor...")
        
        # Retry logic for Kafka connectivity
        for attempt in range(max_retries):
            try:
                self.consumer = StreamConsumer()
                self.producer = StreamProducer()
                logger.info("Successfully connected to Kafka brokers.")
                break
            except Exception as e:
                logger.warning(f"Kafka connection attempt {attempt+1} failed: {e}. Retrying in {retry_delay}s...")
                if attempt < max_retries - 1:
                    time.sleep(retry_delay)
                else:
                    logger.error("Could not connect to Kafka. Exiting.")
                    sys.exit(1)

        self.validator = SchemaValidator()
        self.processor = DataProcessor()

    def _handle_shutdown(self, signum, frame):
        logger.info("Shutdown signal received. Stopping service...")
        self.running = False

    def run(self):
        signal.signal(signal.SIGINT, self._handle_shutdown)
        signal.signal(signal.SIGTERM, self._handle_shutdown)

        logger.info(f"Service started. Polling from {config.INPUT_TOPIC}...")

        try:
            while self.running:
                # 1. Fetch Batch
                raw_batch = self.consumer.poll_batch()
                
                if not raw_batch:
                    # Avoid tight loop if topic is empty
                    time.sleep(0.1)
                    continue

                logger.info(f"Received batch of {len(raw_batch)} events")
                # Debug logging to see what we actually got
                for i, event in enumerate(raw_batch):
                    logger.debug(f"Event {i} keys: {list(event.keys())}")
                valid_events = self.validator.validate_batch(raw_batch)
                
                dropped_count = len(raw_batch) - len(valid_events)
                if dropped_count > 0:
                    logger.warning(f"Dropped {dropped_count} invalid events in batch")

                if not valid_events:
                    continue

                # 3. Process/Clean Batch
                processed_batch = self.processor.process_batch(valid_events)

                # 4. Publish Batch
                if processed_batch:
                    self.producer.send_batch(processed_batch)
                    logger.info(f"Successfully processed and published {len(processed_batch)} events")

        except Exception as e:
            logger.error(f"Fatal error in streaming loop: {e}")
        finally:
            self.consumer.close()
            self.producer.close()
            logger.info("Service connections closed.")

if __name__ == "__main__":
    service = StreamingService()
    service.run()
