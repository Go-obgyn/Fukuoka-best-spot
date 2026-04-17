from datetime import datetime
from pathlib import Path

from flask import Flask, g, send_from_directory

from .auth import load_current_user
from .config import get_config, resolve_upload_root
from .extensions import init_extensions


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_object(get_config())

    if test_config:
        app.config.update(test_config)

    app.config["UPLOAD_ROOT"] = str(resolve_upload_root(app.config.get("UPLOAD_ROOT")))
    Path(app.config["UPLOAD_ROOT"]).mkdir(parents=True, exist_ok=True)

    init_extensions(app)

    from .blueprints.admin import bp as admin_bp
    from .blueprints.auth import bp as auth_bp
    from .blueprints.main import bp as main_bp
    from .blueprints.spots import bp as spots_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(spots_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)

    @app.before_request
    def _load_user():
        load_current_user()

    @app.context_processor
    def inject_globals():
        return {
            "current_user": getattr(g, "current_user", None),
            "current_year": datetime.now().year,
        }

    @app.route("/uploads/<path:filename>")
    def uploaded_file(filename):
        return send_from_directory(app.config["UPLOAD_ROOT"], filename)

    return app
