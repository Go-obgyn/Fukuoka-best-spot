from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import create_app
from app.extensions import db
from app.models import Area, Category, User


AREA_DATA = [
    {"slug": "hakata", "name": "博多", "description": "博多駅・中洲周辺", "sort_order": 1},
    {"slug": "tenjin", "name": "天神", "description": "天神・大名周辺", "sort_order": 2},
    {"slug": "ohori", "name": "大濠", "description": "大濠公園・美術館周辺", "sort_order": 3},
    {"slug": "momochi", "name": "百道浜", "description": "海辺とランドマーク", "sort_order": 4},
]

CATEGORY_DATA = [
    {"slug": "culture", "name": "文化", "description": "神社・美術館・歴史スポット", "sort_order": 1},
    {"slug": "gourmet", "name": "グルメ", "description": "屋台・市場・ご当地グルメ", "sort_order": 2},
    {"slug": "landmark", "name": "景色", "description": "展望・散策・フォトスポット", "sort_order": 3},
    {"slug": "shopping", "name": "買い物", "description": "モール・商業施設", "sort_order": 4},
]


def upsert_area(item: dict, existing: Area | None = None):
    area = existing
    if not area:
        area = Area(slug=item["slug"])
        db.session.add(area)
    area.name = item["name"]
    area.description = item["description"]
    area.sort_order = item["sort_order"]
    area.is_active = True
    return area


def upsert_category(item: dict, existing: Category | None = None):
    category = existing
    if not category:
        category = Category(slug=item["slug"])
        db.session.add(category)
    category.name = item["name"]
    category.description = item["description"]
    category.sort_order = item["sort_order"]
    category.is_active = True
    return category


def upsert_admin(app):
    email = app.config["SEED_ADMIN_EMAIL"].lower().strip()
    password = app.config["SEED_ADMIN_PASSWORD"]
    user = User.query.filter_by(email=email).first()
    if not user:
        user = User.create_admin(email=email, password=password, display_name="Site Admin")
        db.session.add(user)
    else:
        user.display_name = "Site Admin"
        user.role = "admin"
        user.is_active = True
        user.set_password(password)
    return user


def seed_master_data(app):
    existing_areas = {area.slug: area for area in Area.query.all()}
    existing_categories = {category.slug: category for category in Category.query.all()}
    for item in AREA_DATA:
        upsert_area(item, existing_areas.get(item["slug"]))
    for item in CATEGORY_DATA:
        upsert_category(item, existing_categories.get(item["slug"]))
    admin = upsert_admin(app)
    db.session.commit()
    return admin


def main():
    app = create_app()
    with app.app_context():
        seed_master_data(app)
        print("Master seed completed.")


if __name__ == "__main__":
    main()
