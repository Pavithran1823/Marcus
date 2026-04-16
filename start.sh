#!/bin/bash
cd "$(dirname "$0")"
echo "Starting Marcus Environment..."
source venv/bin/activate
python3 marcus.py
