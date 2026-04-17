from flask import flash, g, redirect, render_template, request, url_for

from ...auth import admin_required
from ...extensions import db
from ...forms import SpotForm
from ...models import Spot
from ...services.spots import apply_spot_form, save_spot
from ...storage import get_storage
from . import bp


def _persist_uploaded_images(spot, files):
    storage = get_storage()
    for file_storage in files or []:
        if not file_storage or not file_storage.filename:
            continue
        saved = storage.save(file_storage, folder="spots")
        spot.add_image(
            storage_key=saved["storage_key"],
            alt_text=spot.title,
            mime_type=saved.get("mime_type"),
            byte_size=saved.get("byte_size"),
        )


def _update_image_metadata(spot, form_data):
    primary_image_id = form_data.get("primary_image_id")
    for image in spot.images:
        image.alt_text = form_data.get(f"image_alt_{image.id}", image.alt_text).strip() or spot.title
        image.is_primary = str(image.id) == str(primary_image_id) if primary_image_id else image.is_primary

    if spot.images and not any(image.is_primary for image in spot.images):
        spot.images[0].is_primary = True


@bp.get("/spots/")
@admin_required
def spot_index():
    spots = Spot.query.order_by(Spot.updated_at.desc()).all()
    return render_template("admin/spot_index.html", spots=spots)


@bp.route("/spots/new/", methods=["GET", "POST"])
@admin_required
def spot_create():
    form = SpotForm()
    if form.validate_on_submit():
        spot = apply_spot_form(Spot(), form, g.current_user)
        _persist_uploaded_images(spot, form.images.data)
        save_spot(spot)
        flash("スポットを登録しました。", "success")
        if spot.publication_status == "published":
            return redirect(url_for("spots.detail", slug=spot.slug))
        return redirect(url_for("admin.spot_edit", spot_id=spot.id))
    return render_template("admin/spot_form.html", form=form, spot=None, page_title="スポット登録")


@bp.route("/spots/<int:spot_id>/edit/", methods=["GET", "POST"])
@admin_required
def spot_edit(spot_id):
    spot = db.get_or_404(Spot, spot_id)
    if request.method == "POST":
        form = SpotForm()
    else:
        form = SpotForm(obj=spot)
        form.area_id.data = spot.area_id
        form.category_id.data = spot.category_id
        form.publication_status.data = spot.publication_status

    if form.validate_on_submit():
        apply_spot_form(spot, form, g.current_user)
        _persist_uploaded_images(spot, form.images.data)
        _update_image_metadata(spot, request.form)
        db.session.commit()
        flash("スポットを更新しました。", "success")
        return redirect(url_for("admin.spot_edit", spot_id=spot.id))

    return render_template("admin/spot_form.html", form=form, spot=spot, page_title="スポット編集")
