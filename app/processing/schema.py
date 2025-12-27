import json
from jsonschema import validate, ValidationError
from app.config import config
from app.logger import get_logger

logger = get_logger(__name__)

class SchemaValidator:
    def __init__(self, schema_path: str = None):
        self.schema_path = schema_path or config.SCHEMA_PATH
        self.schema = self._load_schema()

    def _load_schema(self):
        try:
            with open(self.schema_path, "r") as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load schema from {self.schema_path}: {e}")
            raise

    def validate_event(self, event: dict) -> bool:
        try:
            validate(instance=event, schema=self.schema)
            return True
        except ValidationError as e:
            logger.warning(f"Schema validation failed: {e.message}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error during validation: {e}")
            return False
            
    def validate_batch(self, batch: list) -> list:
        return [event for event in batch if self.validate_event(event)]
