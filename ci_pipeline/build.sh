#!/bin/bash
set -e # Exit immediately if a command exits with a non-zero status.

echo "--- INSTALLING DEPENDENCIES ---"
pip install -r requirements.txt

echo "--- RUNNING TESTS ---"
pytest

echo "--- BUILDING DOCKER IMAGE ---"
docker build -t my-app:latest .
