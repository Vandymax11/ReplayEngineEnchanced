from flask import Flask, jsonify, request
from ReplayEnhanced import ReplayEngine

app = Flask(__name__)
engine = ReplayEngine()

@app.route('/start', methods=['POST'])
def start_replay():
    engine.start_replay()
    return jsonify({'status': 'Replay started'})

@app.route('/stop', methods=['POST'])
def stop_replay():
    engine.stop_replay()
    return jsonify({'status': 'Replay stopped'})

if __name__ == '__main__':
    app.run(port=5000)