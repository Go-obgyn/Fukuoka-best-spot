from flask import current_app

from .local import LocalImageStorage


def get_storage():
    return LocalImageStorage(current_app.config["UPLOAD_ROOT"])
