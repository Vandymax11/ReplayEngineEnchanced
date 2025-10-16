#!/bin/bash

# Quick start script

pip install -r requirements.txt

# Start services in background
python fluentd_integration.py &
python api_server.py &
python dashboard.py &

# Start replay
python ReplayEnhanced.py