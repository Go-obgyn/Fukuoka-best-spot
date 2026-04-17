from flask import render_template, request

from ...models import Area, Category
from ...services.spots import get_public_spot_or_404, list_public_spots
from . import bp


@bp.get("/")
def index():
    area_slug = request.args.get("area")
    category_slug = request.args.get("category")
    spots, selected_area, selected_category = list_public_spots(area_slug, category_slug)
    areas = Area.query.filter_by(is_active=True).order_by(Area.sort_order, Area.name).all()
    categories = Category.query.filter_by(is_active=True).order_by(Category.sort_order, Category.name).all()
    return render_template(
        "spots/index.html",
        spots=spots,
        areas=areas,
        categories=categories,
        selected_area=selected_area,
        selected_category=selected_category,
    )


@bp.get("/<slug>/")
def detail(slug):
    spot = get_public_spot_or_404(slug)
    return render_template("spots/detail.html", spot=spot)
