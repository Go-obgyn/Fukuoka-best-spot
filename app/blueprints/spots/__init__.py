from flask import Blueprint


bp = Blueprint("spots", __name__, url_prefix="/spots")


from . import routes  # noqa: E402,F401
