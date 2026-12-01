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


if __name__ == "__main__":
    app.run(debug=True, port=5000)
