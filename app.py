"""Sample service used only to test code scanning (CodeQL) and dependency alerts (Dependabot).

It is fictional and contains deliberate flaws. Do not reuse any of this code.
"""
import os
import sqlite3
import subprocess

import yaml
from flask import Flask, request

app = Flask(__name__)

DB_PATH = os.environ.get("DEMO_DB", "demo.db")


def get_db():
    return sqlite3.connect(DB_PATH)


@app.route("/health")
def health():
    return {"status": "up"}


@app.route("/readings")
def readings():
    # Deliberate flaw 1: SQL built from user input (SQL injection).
    meter = request.args.get("meter", "")
    query = "SELECT meter, kwh FROM readings WHERE meter = '" + meter + "'"
    rows = get_db().execute(query).fetchall()
    return {"rows": rows}


@app.route("/ping")
def ping():
    # Deliberate flaw 2: user input passed to a shell (command injection).
    host = request.args.get("host", "localhost")
    out = subprocess.run("ping -c 1 " + host, shell=True, capture_output=True, text=True)
    return {"output": out.stdout}


@app.route("/config", methods=["POST"])
def config():
    # Deliberate flaw 3: unsafe YAML loading of request data.
    data = yaml.load(request.data, Loader=yaml.Loader)
    return {"keys": list(data.keys()) if isinstance(data, dict) else []}


if __name__ == "__main__":
    # Deliberate flaw 4: debug server open on all interfaces.
    app.run(host="0.0.0.0", port=8080, debug=True)
