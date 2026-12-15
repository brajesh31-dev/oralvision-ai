"""Loopback-only historical interface; no uploads or inference."""
from pathlib import Path

from flask import Flask, abort, jsonify, send_from_directory

ROOT = Path(__file__).resolve().parent
ASSETS = frozenset({"styles.css"})
app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.get("/")
def index():
    return send_from_directory(ROOT, "index.html")


@app.get("/static/<path:asset>")
def static_files(asset):
    if asset not in ASSETS:
        abort(404)
    return send_from_directory(ROOT, asset)


@app.post("/predict")
def predict():
    return jsonify(error="This archived interface accepts no images and performs no analysis."), 410


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5001)
