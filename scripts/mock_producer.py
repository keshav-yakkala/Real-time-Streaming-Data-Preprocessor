import json
import time
import random
from kafka import KafkaProducer
from datetime import datetime, timezone

def generate_mock_event():
    countries = [" india ", " usa ", " germany ", " japan "]
    return {
        "UserID": str(random.randint(100, 999)),
        "Age": str(random.randint(18, 60)),
        "Timestamp": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "Country": random.choice(countries)
    }

def main():
    producer = KafkaProducer(
        bootstrap_servers=['localhost:9092'],
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )
    
    print("Starting mock event generator... (Ctrl+C to stop)")
    try:
        while True:
            event = generate_mock_event()
            producer.send('raw_events', value=event)
            print(f"Sent: {event}")
            time.sleep(2)
    except KeyboardInterrupt:
        print("Stopped.")
    finally:
        producer.close()

if __name__ == "__main__":
    main()
