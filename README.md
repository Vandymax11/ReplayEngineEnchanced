# Replay Engine

A minimal replay engine for log events with bug detection, dashboard, API, and reporting.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Run with Docker: `docker-compose up`
3. Or manually:
   - Start Fluentd receiver: `python fluentd_integration.py`
   - Start API: `python api_server.py`
   - Start Dashboard: `python dashboard.py`
   - Run Replay: `python ReplayEnhanced.py`

## Features
- Replays events from logs.
- Detects bugs like SQL injection and XSS.
- Dashboard with live metrics.
- API to control replay.
- Root cause analysis and HTML reports.

See `start.sh` for quick start.