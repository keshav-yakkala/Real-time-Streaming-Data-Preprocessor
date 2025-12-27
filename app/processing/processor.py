import pandas as pd
import numpy as np
from typing import List, Dict, Any
from app.logger import get_logger

logger = get_logger(__name__)

class DataProcessor:
    def __init__(self):
        pass

    def process_batch(self, events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        if not events:
            return []

        try:
            df = pd.DataFrame(events)

            # 1. Standardize Field Names (snake_case)
            # A more robust camelCase/PascalCase to snake_case converter
            import re
            def to_snake(name):
                name = name.strip()
                if name.lower() == 'userid': return 'user_id'
                s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
                return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower().replace(' ', '_')

            df.columns = [to_snake(col) for col in df.columns]

            # 2. Data Cleaning: Trim whitespace for all string columns
            for col in df.select_dtypes(include=['object']).columns:
                df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

            # 3. Data Normalization: Conver numeric strings to numbers
            if 'user_id' in df.columns:
                df['user_id'] = pd.to_numeric(df['user_id'], errors='coerce').fillna(0).astype(int)
            
            if 'age' in df.columns:
                df['age'] = pd.to_numeric(df['age'], errors='coerce').fillna(0).astype(int)

            # 4. Data Normalization: ISO-8601 Timestamps
            if 'timestamp' in df.columns:
                # Assuming input format like '01/01/2025 10:30' as per sample
                df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
                # Fallback for invalid dates
                df['timestamp'] = df['timestamp'].fillna(pd.Timestamp.now())
                df['timestamp'] = df['timestamp'].dt.strftime('%Y-%m-%dT%H:%M:%S')

            # 5. Handle Nulls/Defaults
            # Convert NaN to None for JSON serializability
            df = df.replace({np.nan: None})

            # 6. Specific Transform (e.g. Nationality normalization)
            if 'country' in df.columns:
                df['country'] = df['country'].str.title()

            # 7. Remove Unwanted Fields (Whitelisting only required fields)
            allowed_fields = ['user_id', 'age', 'timestamp', 'country']
            existing_fields = [f for f in allowed_fields if f in df.columns]
            df = df[existing_fields]

            return df.to_dict(orient='records')

        except Exception as e:
            logger.error(f"Error during batch processing: {e}")
            return []
