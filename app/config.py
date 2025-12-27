import os
import yaml
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    def __init__(self, config_path: str = "config/config.yaml"):
        self.config_path = Path(config_path)
        self.settings = self._load_yaml()
        self._load_env_overrides()

    def _load_yaml(self):
        if self.config_path.exists():
            with open(self.config_path, "r") as f:
                return yaml.safe_load(f)
        return {}

    def _load_env_overrides(self):
        # Kafka Overrides
        self.KAFKA_BROKERS = os.getenv("KAFKA_BROKERS", self.settings.get("kafka", {}).get("bootstrap_servers", "localhost:9092")).split(",")
        self.INPUT_TOPIC = os.getenv("INPUT_TOPIC", self.settings.get("kafka", {}).get("input_topic", "raw_events"))
        self.OUTPUT_TOPIC = os.getenv("OUTPUT_TOPIC", self.settings.get("kafka", {}).get("output_topic", "processed_events"))
        self.CONSUMER_GROUP = os.getenv("CONSUMER_GROUP", self.settings.get("kafka", {}).get("consumer_group", "preprocessor_group"))

        # Processing Overrides
        self.BATCH_SIZE = int(os.getenv("BATCH_SIZE", self.settings.get("processing", {}).get("batch_size", 100)))
        self.SCHEMA_PATH = os.getenv("SCHEMA_PATH", self.settings.get("processing", {}).get("schema_path", "schemas/event_schema.json"))

        # Logging Overrides
        self.LOG_LEVEL = os.getenv("LOG_LEVEL", self.settings.get("logging", {}).get("level", "INFO")).upper()

config = Config()
