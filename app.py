import os

from flask import Flask, render_template

from config import SECRET_KEY
from routes.exhibit import exhibit_bp
from routes.main import main_bp
from routes.phishing import phishing_bp
from routes.qr_security import qr_bp
from routes.upi import upi_bp
from routes.materials import materials_bp


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY
    if os.environ.get("RENDER"):
        from werkzeug.middleware.proxy_fix import ProxyFix
        app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1)

    app.register_blueprint(exhibit_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(phishing_bp)
    app.register_blueprint(qr_bp)
    app.register_blueprint(upi_bp)
    app.register_blueprint(materials_bp)

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("base.html", title="Page Not Found",
                               page_content="The requested exhibition page could not be found.",
                               simple_404=True), 404

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)

