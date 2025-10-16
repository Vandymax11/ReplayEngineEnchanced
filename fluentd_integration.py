from flask import Flask, request

app = Flask(__name__)

@app.route('/logs', methods=['POST'])
def receive_logs():
    log_data = request.json
    with open('logs/events.log', 'a') as log_file:
        log_file.write(json.dumps(log_data) + '\n')
    return 'Log received', 200

if __name__ == '__main__':
    app.run(port=8080)