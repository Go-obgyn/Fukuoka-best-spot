from flask import render_template

from ...models import Area, Category, Spot
from . import bp


@bp.get("/")
def index():
    featured_spots = (
        Spot.query.filter_by(publication_status="published")
        .order_by(Spot.is_featured.desc(), Spot.title.asc())
        .limit(6)
        .all()
    )
    hero_spot = featured_spots[0] if featured_spots else None
    areas = Area.query.filter_by(is_active=True).order_by(Area.sort_order, Area.name).limit(6).all()
    categories = (
        Category.query.filter_by(is_active=True).order_by(Category.sort_order, Category.name).limit(6).all()
    )
    return render_template(
        "main/index.html",
        featured_spots=featured_spots,
        hero_spot=hero_spot,
        areas=areas,
        categories=categories,
    )
