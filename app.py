from pathlib import Path
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/preloaded_data.js")
def preloaded_data():
    return send_from_directory(BASE_DIR, "preloaded_data.js", mimetype="application/javascript")


@app.route("/manifest.json")
def manifest():
    return send_from_directory(BASE_DIR, "manifest.json", mimetype="application/manifest+json")


@app.route("/sw.js")
def service_worker():
    return send_from_directory(BASE_DIR, "sw.js", mimetype="application/javascript")


@app.route("/icon-192.png")
def icon_192():
    return send_from_directory(BASE_DIR, "icon-192.png", mimetype="image/png")


@app.route("/icon-512.png")
def icon_512():
    return send_from_directory(BASE_DIR, "icon-512.png", mimetype="image/png")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
