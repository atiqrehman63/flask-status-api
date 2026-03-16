from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask status API running"

@app.route("/status")
def status():
    return {"service": "flask-status-api", "status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)