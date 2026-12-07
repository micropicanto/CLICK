import json
from pathlib import Path

from flask import Blueprint, render_template

upi_bp = Blueprint("upi", __name__)


def load_examples():
    path = Path(__file__).parent.parent / "data" / "upi_examples.json"
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


@upi_bp.route("/upi")
def upi():
    from tools.generate_payment_images import generate_payment_screenshots
    generate_payment_screenshots()
    return render_template("upi.html", examples=load_examples())
