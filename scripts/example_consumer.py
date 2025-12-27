import json
from kafka import KafkaConsumer

def main():
    # This acts as a completely different system (System B)
    # It only wants to see the PERFECT, CLEAN data.
    consumer = KafkaConsumer(
        'processed_events',
        bootstrap_servers=['localhost:9092'],
        auto_offset_reset='earliest',
        enable_auto_commit=True,
        group_id='analytics-system-example',
        value_deserializer=lambda v: json.loads(v.decode('utf-8'))
    )

    print("--- [System B: Analytics/Storage Engine] ---")
    print("Waiting for CLEAN data from the Preprocessor...")
    
    try:
        for message in consumer:
            clean_data = message.value
            print(f"\nRECEIVED CLEAN DATA:")
            print(json.dumps(clean_data, indent=2))
            
            # This is where you would:
            # - Save to a SQL Database
            # - Feed to an AI Model
            # - Trigger an Alert
            
    except KeyboardInterrupt:
        print("\nStopping Analytics System...")
    finally:
        consumer.close()

if __name__ == "__main__":
    main()
