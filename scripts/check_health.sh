#!/bin/bash

url="${1:-http://127.0.0.1:8998/}"
timeout="${2:-5}"

echo "Checking system health..."

if [ ! -f data/ops/sample.log ]; then
    echo "Log file not found"
    exit 1
fi

errors=$(grep -c "ERROR" data/ops/sample.log)
echo "Total errors: $errors"

if curl -s --max-time "$timeout" "$url" > /dev/null; then
    echo "Service is running"
else
    echo "Service is unavailable"
    exit 1
fi
