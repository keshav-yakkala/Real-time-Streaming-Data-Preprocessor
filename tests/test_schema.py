import pytest
import os
import json
from app.processing.schema import SchemaValidator

def test_schema_validation_success():
    # Use real schema for test
    validator = SchemaValidator()
    valid_event = {
        "UserID": 101,
        "Age": 24,
        "Timestamp": "2025-01-01 10:30",
        "Country": "India"
    }
    assert validator.validate_event(valid_event) is True

def test_schema_validation_failure():
    validator = SchemaValidator()
    # Missing Timestamp
    invalid_event = {
        "UserID": 101,
        "Age": "20",
        "Country": "USA"
    }
    assert validator.validate_event(invalid_event) is False
