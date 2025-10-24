from flask import Flask

app = Flask(__name__)

@app.route('/receive')
def receive_message():
    return "Hello from Service2! Received message."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)