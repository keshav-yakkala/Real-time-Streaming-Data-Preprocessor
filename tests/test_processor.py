import pytest
from app.processing.processor import DataProcessor

def test_processing_normalization():
    processor = DataProcessor()
    raw_data = [
        {
            "UserID": " 101 ",
            "Age": "24",
            "Timestamp": "01/01/2025 10:30",
            "Country": " india "
        }
    ]
    
    processed = processor.process_batch(raw_data)
    
    assert len(processed) == 1
    event = processed[0]
    
    # Check key renaming
    assert "user_id" in event
    assert "age" in event
    
    # Check types
    assert isinstance(event["user_id"], int)
    assert event["user_id"] == 101
    assert isinstance(event["age"], int)
    assert event["age"] == 24
    
    # Check normalization
    assert event["country"] == "India"
    assert event["timestamp"] == "2025-01-01T10:30:00"

def test_processing_empty_batch():
    processor = DataProcessor()
    assert processor.process_batch([]) == []

def test_removal_of_unwanted_fields():
    processor = DataProcessor()
    raw_data = [
        {
            "UserID": "101",
            "Age": "24",
            "Timestamp": "2025-01-01 10:00",
            "Country": "USA",
            "UnwantedField": "SecretData"
        }
    ]
    processed = processor.process_batch(raw_data)
    assert "unwanted_field" not in processed[0]
    assert "user_id" in processed[0]
