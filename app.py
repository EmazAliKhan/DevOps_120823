
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/status route")
def home():
return jsonify(status="not-ok")

if __name__ == "__main__":
app.run(port=5000)
