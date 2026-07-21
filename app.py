from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "status": "OK",
        "message": "Task Manager API"
    }

@app.route("/health")
def health():
    return {"health": "UP"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
