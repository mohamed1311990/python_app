from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return "Hello from Python v1 \n"

@app.get("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    # 0.0.0.0 is important inside Docker so it’s reachable from outside the container
    app.run(host="0.0.0.0", port=8000)
