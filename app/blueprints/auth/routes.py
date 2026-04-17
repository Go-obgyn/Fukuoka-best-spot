from flask import flash, redirect, render_template, request, session, url_for

from ...extensions import db
from ...forms import LoginForm
from ...models import User
from . import bp


@bp.route("/login/", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower().strip()).first()
        if user and user.check_password(form.password.data):
            session.clear()
            session["user_id"] = user.id
            user.touch_login()
            db.session.commit()
            flash("ログインしました。", "success")
            return redirect(request.args.get("next") or url_for("admin.spot_index"))
        flash("メールアドレスまたはパスワードが正しくありません。", "danger")
    return render_template("auth/login.html", form=form)


@bp.post("/logout/")
def logout():
    session.clear()
    flash("ログアウトしました。", "info")
    return redirect(url_for("main.index"))
