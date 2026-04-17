from datetime import datetime, timezone

from flask import abort

from ..extensions import db
from ..models import Area, Category, Spot
from .slugs import unique_slug


def list_public_spots(area_slug: str | None = None, category_slug: str | None = None):
    query = (
        Spot.query.filter_by(publication_status="published")
        .join(Area)
        .join(Category)
        .order_by(Spot.is_featured.desc(), Spot.title.asc())
    )
    selected_area = None
    selected_category = None

    if area_slug:
        selected_area = Area.query.filter_by(slug=area_slug, is_active=True).first()
        if selected_area:
            query = query.filter(Spot.area_id == selected_area.id)
    if category_slug:
        selected_category = Category.query.filter_by(slug=category_slug, is_active=True).first()
        if selected_category:
            query = query.filter(Spot.category_id == selected_category.id)

    return query.all(), selected_area, selected_category


def get_public_spot_or_404(slug: str):
    spot = Spot.query.filter_by(slug=slug, publication_status="published").first()
    if not spot:
        abort(404)
    return spot


def apply_spot_form(spot, form, current_user):
    if not spot.slug:
        spot.slug = unique_slug(Spot, form.title.data, current_id=spot.id)

    spot.title = form.title.data.strip()
    spot.summary = form.summary.data.strip()
    spot.description = form.description.data.strip()
    spot.address = form.address.data.strip()
    spot.latitude = form.latitude.data
    spot.longitude = form.longitude.data
    spot.official_url = form.official_url.data.strip() if form.official_url.data else None
    spot.business_hours = form.business_hours.data.strip() if form.business_hours.data else None
    spot.area_id = form.area_id.data
    spot.category_id = form.category_id.data
    spot.publication_status = form.publication_status.data
    spot.updated_by_user_id = current_user.id

    if not spot.created_by_user_id:
        spot.created_by_user_id = current_user.id

    if spot.publication_status == "published" and not spot.published_at:
        spot.published_at = datetime.now(timezone.utc)
    if spot.publication_status != "published":
        spot.published_at = None

    return spot


def save_spot(spot):
    db.session.add(spot)
    db.session.commit()
    return spot
