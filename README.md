# Real-time Streaming Data Preprocessor

## Overview
A production-ready real-time data streaming preprocessor built with Python and Apache Kafka. It consumes JSON events, validates them against a schema, cleanses/normalizes the data, and publishes the results to a downstream Kafka topic.

## System Architecture
```mermaid
graph LR
    P[Event Producer] -->|JSON| K1(Kafka: raw_events)
    K1 --> DS[Streaming Preprocessor]
    subgraph Preprocessor
        V[Schema Validator] --> C[Data Cleaner]
        C --> N[Normalizer]
    end
    DS -->|Processed| K2(Kafka: processed_events)
    K2 --> C1[Consumer 1]
    K2 --> C2[Consumer 2]
```

## Features
- **Scalable Consumer**: Batch-based polling for high throughput.
- **Strict Validation**: JSON Schema-based validation for incoming events.
- **Data Normalization**: Automatic handling of timestamps and data types.
- **Dockerized**: Easy deployment using Docker Compose.
- **Robust Error Handling**: Graceful handling of Kafka connectivity and malformed data.

## Tech Stack
- **Language**: Python 3.11+
- **Message Broker**: Apache Kafka
- **Validation**: JSON Schema
- **Containerization**: Docker & Docker Compose

## Project Structure
```text
reaidy.io/
├── app/                  # Main application logic
│   ├── kafka/            # Consumer & Producer wrappers
│   ├── processing/       # Schema validation & Cleaning logic
│   ├── config.py         # App configuration
│   └── main.py           # Entry point
├── config/               # Static configuration files (YAML)
├── schemas/              # JSON Schemas
├── scripts/              # Helper & Mock scripts
├── tests/                # Unit tests
└── docker-compose.yml    # Infrastructure orchestration
```

## Getting Started

### Prerequisites
- Docker & Docker Compose
- Python 3.11+ (for local development)

### Running with Docker
```bash
docker-compose up --build
```

### Manual Execution (Python)
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the service:
   ```bash
   python -m app.main
   ```

## Configuration
Configuration can be managed via `config/config.yaml` or environment variables (found in `.env`).

| Variable | Description | Default |
|----------|-------------|---------|
| KAFKA_BROKERS | Kafka Broker addresses | localhost:9092 |
| INPUT_TOPIC | Source Kafka topic | raw_events |
| OUTPUT_TOPIC | Destination Kafka topic | processed_events |
| LOG_LEVEL | Application log level | INFO |

## Testing
Run unit tests using `pytest`:
```bash
pytest tests/
```
