"""Serve the same self-contained exhibition used by the offline edition."""
from pathlib import Path
from flask import Blueprint, Response, abort, send_from_directory

ROOT = Path(__file__).resolve().parents[1]
exhibit_bp = Blueprint("exhibit", __name__)

def exhibition(entry="home"):
    html = (ROOT / "index.html").read_text(encoding="utf-8-sig")
    return Response(html.replace('data-entry="home"', f'data-entry="{entry}" data-host="flask"'), mimetype="text/html")

@exhibit_bp.get("/index.html")
def index_file():
    return exhibition()

@exhibit_bp.get("/assets/<path:name>")
def asset(name):
    return send_from_directory(ROOT / "assets", name)

@exhibit_bp.get("/generated/<group>/<name>")
def print_asset(group, name):
    if group not in ("cards", "pdf", "posters") or Path(name).suffix.lower() not in (".pdf", ".png"):
        abort(404)
    return send_from_directory(ROOT / "generated" / group, name, as_attachment=True)

@exhibit_bp.get("/CLICK_Exhibition_Slideshow_Final.pptx")
def slides():
    return send_from_directory(ROOT, "CLICK_Exhibition_Slideshow_Final.pptx", as_attachment=True)
