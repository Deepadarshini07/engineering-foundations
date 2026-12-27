#!/bin/bash

if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <logfile>"
    exit 1
fi

file="$1"

if [ ! -f "$file" ]; then
    echo "Error: Log file not found"
    exit 1
fi

echo "INFO: $(grep -c 'INFO' "$file")"
echo "WARNING: $(grep -c 'WARNING' "$file")"
echo "ERROR: $(grep -c 'ERROR' "$file")"
