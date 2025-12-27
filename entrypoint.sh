#!/bin/bash
set -e

echo "Starting Real-time Streaming Data Preprocessor..."

# Run migrations or setup if needed (none for this simple case)

# Execute the main application
exec python -m app.main
