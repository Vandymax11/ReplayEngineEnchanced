import json
import time
import requests
import yaml
from prometheus_client import Counter, start_http_server
from bug_detector import detect_bugs
from root_cause_analyzer import analyze_root_cause
from html_report_generator import generate_report

# Prometheus metrics
replay_counter = Counter('replay_events_total', 'Total replayed events')
error_counter = Counter('replay_errors_total', 'Total errors during replay')

class ReplayEngine:
    def __init__(self, config_path='config/replay_config.yml'):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        self.log_path = self.config['log_path']
        self.target_url = self.config['target_url']
        self.checkpoint_file = 'logs/replay.checkpoint.json'
        self.running = False
        start_http_server(self.config['prometheus_port'])

    def start_replay(self):
        self.running = True
        try:
            with open(self.checkpoint_file, 'r') as f:
                checkpoint = json.load(f)
                start_line = checkpoint.get('last_line', 0)
        except FileNotFoundError:
            start_line = 0

        with open(self.log_path, 'r') as log_file:
            lines = log_file.readlines()
            for i, line in enumerate(lines[start_line:], start=start_line):
                if not self.running:
                    break
                event = json.loads(line.strip())
                bugs = detect_bugs(event)
                if bugs:
                    cause = analyze_root_cause(event, bugs)
                    generate_report(bugs, cause)
                    error_counter.inc()
                self._replay_event(event)
                replay_counter.inc()
                self._save_checkpoint(i + 1)
                time.sleep(0.1)  # Simulate delay

    def stop_replay(self):
        self.running = False

    def _replay_event(self, event):
        method = event.get('method', 'GET')
        url = self.target_url + event.get('path', '/')
        data = event.get('payload', {})
        try:
            if method == 'GET':
                requests.get(url, params=data)
            elif method == 'POST':
                requests.post(url, json=data)
            # Add other methods as needed
        except Exception as e:
            with open('logs/replay.errors.log', 'a') as err_log:
                err_log.write(f"Error replaying {event}: {str(e)}\n")

    def _save_checkpoint(self, line_num):
        with open(self.checkpoint_file, 'w') as f:
            json.dump({'last_line': line_num}, f)

if __name__ == '__main__':
    engine = ReplayEngine()
    engine.start_replay()