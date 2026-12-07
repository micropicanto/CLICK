import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
SECRET_KEY = os.environ.get("CLICK_SECRET_KEY", "local-exhibition-only")
DATABASE = os.path.join(BASE_DIR, "data", "click.db")
GENERATED_DIR = os.path.join(BASE_DIR, "generated")

