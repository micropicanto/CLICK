from io import BytesIO
import qrcode
from routes.exhibit import exhibition
from flask import Blueprint, render_template, send_file, url_for, abort
qr_bp = Blueprint("qr", __name__)
@qr_bp.get("/qr-security")
def qr_security():
    return exhibition("qr")

@qr_bp.get("/qr-security/scan")
def qr_security_original():
    return render_template("qr-security.html", safe_qr="safe-exhibition.png", training_qr="training-qr.png", safe_destination_url=url_for("qr.qr_safe", _external=True), training_destination_url=url_for("qr.qr_training", _external=True))
@qr_bp.get("/qr-demo/safe")
def qr_safe():
    return render_template("base.html", title="MEA CLICK Exhibition Information", qr_demo="safe")
@qr_bp.get("/qr-demo/training")
def qr_training():
    return render_template("base.html", title="Training QR", qr_demo="training")
@qr_bp.get("/generated/qr/<filename>")
def serve_qr(filename):
    endpoints = {"safe-exhibition.png":"qr.qr_safe", "training-qr.png":"qr.qr_training"}
    if filename not in endpoints: abort(404)
    image = BytesIO()
    qrcode.make(url_for(endpoints[filename], _external=True)).save(image, format="PNG")
    image.seek(0)
    return send_file(image, mimetype="image/png", max_age=0)
