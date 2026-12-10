from routes.exhibit import exhibition
from flask import Blueprint, render_template

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    return exhibition()


@main_bp.route("/training")
def training():
    return render_template("training.html")


@main_bp.route("/report")
def report():
    return render_template("base.html", title="Reporting and Help",
                           report_page=True)
