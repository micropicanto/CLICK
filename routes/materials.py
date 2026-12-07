from flask import Blueprint, render_template, jsonify

from tools.generate_all import generate_all

materials_bp = Blueprint("materials", __name__)


@materials_bp.route("/materials")
def materials():
    return render_template("materials.html")


@materials_bp.route("/api/generate-materials", methods=["POST"])
def generate_materials():
    try:
        files = generate_all()
        return jsonify({"success": True, "files": files})
    except Exception as exc:
        return jsonify({"success": False, "error": str(exc)}), 500
