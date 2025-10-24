from flask import Flask
import requests

app = Flask(__name__)

@app.route('/send')
def send_message():
    response = requests.get('http://service2:5001/receive')
    return f"Message sent to Service2. Response: {response.text}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)