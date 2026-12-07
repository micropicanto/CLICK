from pathlib import Path

import qrcode
from flask import Blueprint, render_template, send_file, request

qr_bp = Blueprint("qr", __name__)


def ensure_qr(path, destination):
    path.parent.mkdir(parents=True, exist_ok=True)
    image = qrcode.make(destination)
    image.save(path)
    return path


@qr_bp.route("/qr-security")
def qr_security():
    base = Path(__file__).parent.parent / "generated" / "qr"
    public_base = request.host_url.rstrip("/")
    safe = ensure_qr(base / "safe-exhibition.png", public_base + "/qr-demo/safe")
    training = ensure_qr(base / "training-qr.png", public_base + "/qr-demo/training")
    return render_template("qr-security.html",
                           safe_qr=safe.name,
                           training_qr=training.name,
                           safe_destination=safe.parent.joinpath(safe.name).name,
                           safe_destination_url=public_base + "/qr-demo/safe",
                           training_destination_url=public_base + "/qr-demo/training")


@qr_bp.route("/qr-demo/safe")
def qr_safe():
    return render_template("base.html", title="MEA CLICK Exhibition Information",
                           qr_demo="safe")


@qr_bp.route("/qr-demo/training")
def qr_training():
    return render_template("base.html", title="Training QR",
                           qr_demo="training")


@qr_bp.route("/generated/qr/<path:filename>")
def serve_qr(filename):
    path = Path(__file__).parent.parent / "generated" / "qr" / filename
    if not path.is_file():
        return "QR code not found", 404
    return send_file(path, mimetype="image/png")
