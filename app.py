import json
import re
from pathlib import Path

from flask import Flask

from devops import COMMAND_LEVELS, INCIDENTS, PIPELINES

app = Flask(__name__)
PAGE = Path(__file__).with_name("devOps_quest.html")


@app.route("/")
def home():
    data = json.dumps({"cmd": COMMAND_LEVELS, "pipe": PIPELINES, "inc": INCIDENTS})
    html = PAGE.read_text(encoding="utf-8")
    # swap the questions inside the page for the ones in devops_quest.py
    return re.sub(r"const DATA = .*;", lambda _: f"const DATA = {data};", html, count=1)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)