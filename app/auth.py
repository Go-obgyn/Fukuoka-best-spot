from functools import wraps

from flask import abort, g, redirect, session, url_for

from .extensions import db
from .models import User


def load_current_user():
    user_id = session.get("user_id")
    g.current_user = db.session.get(User, user_id) if user_id else None


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not getattr(g, "current_user", None):
            return redirect(url_for("auth.login", next=url_for("admin.spot_create")))
        return view(*args, **kwargs)

    return wrapped_view


def admin_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        user = getattr(g, "current_user", None)
        if not user:
            return redirect(url_for("auth.login", next=url_for("admin.spot_create")))
        if user.role != "admin":
            abort(403)
        return view(*args, **kwargs)

    return wrapped_view
