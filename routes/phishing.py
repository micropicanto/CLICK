import json
from pathlib import Path

from routes.exhibit import exhibition
from flask import Blueprint, render_template

phishing_bp = Blueprint("phishing", __name__)


def load_examples():
    path = Path(__file__).parent.parent / "data" / "phishing_examples.json"
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


@phishing_bp.route("/phishing")
def phishing():
    return exhibition("instagram")

@phishing_bp.get("/phishing/quiz")
def phishing_original():
    return render_template("phishing.html", examples=load_examples())


@phishing_bp.route("/phishing-training")
def phishing_training():
    return render_template("training.html", phishing_training=True)
