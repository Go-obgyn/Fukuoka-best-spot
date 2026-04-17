import io
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import create_app
from app.extensions import db
from app.models import Area, Category, Spot, SpotImage, User


@pytest.fixture()
def app():
    upload_dir = Path(tempfile.mkdtemp(prefix="fukuoka-uploads-"))
    database_fd, database_path = tempfile.mkstemp(prefix="fukuoka-test-", suffix=".sqlite3")
    os.close(database_fd)
    Path(database_path).unlink(missing_ok=True)

    app = create_app(
        {
            "TESTING": True,
            "WTF_CSRF_ENABLED": False,
            "SQLALCHEMY_DATABASE_URI": f"sqlite:///{database_path}",
            "UPLOAD_ROOT": str(upload_dir),
        }
    )

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()

    shutil.rmtree(upload_dir, ignore_errors=True)


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def admin_user(app):
    with app.app_context():
        user = User.create_admin(
            email="admin@example.com",
            password="password123",
            display_name="Admin User",
        )
        db.session.add(user)
        db.session.commit()
        return user.id


@pytest.fixture()
def taxonomy(app):
    with app.app_context():
        area_a = Area(name="博多", slug="hakata", description="博多エリア")
        area_b = Area(name="天神", slug="tenjin", description="天神エリア")
        category_food = Category(name="グルメ", slug="gourmet", description="食を楽しむ")
        category_culture = Category(name="文化", slug="culture", description="文化施設")
        db.session.add_all([area_a, area_b, category_food, category_culture])
        db.session.commit()
        return {
            "areas": {"hakata": area_a.id, "tenjin": area_b.id},
            "categories": {"gourmet": category_food.id, "culture": category_culture.id},
        }


@pytest.fixture()
def logged_in_client(client, admin_user):
    with client.session_transaction() as session:
        session["user_id"] = admin_user
    return client


def make_svg_bytes(title: str) -> bytes:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">
  <rect width="1200" height="800" fill="#FF385C" />
  <rect x="80" y="80" width="1040" height="640" rx="32" fill="#FFFFFF" opacity="0.18" />
  <text x="80" y="320" fill="#FFFFFF" font-size="72" font-family="Arial, Helvetica, sans-serif">{title}</text>
  <text x="80" y="420" fill="#FFFFFF" font-size="36" font-family="Arial, Helvetica, sans-serif">Fukuoka Demo Image</text>
</svg>""".encode("utf-8")


@pytest.fixture()
def published_spots(app, admin_user, taxonomy):
    with app.app_context():
        hakata_gourmet = Spot(
            title="屋台めぐり",
            slug="yatai-meguri",
            summary="福岡の屋台文化を体験できるスポット",
            description="夜の福岡を代表する屋台を楽しめます。",
            address="福岡市博多区中洲",
            latitude=33.5933,
            longitude=130.4017,
            official_url="https://example.com/yatai",
            publication_status="published",
            area_id=taxonomy["areas"]["hakata"],
            category_id=taxonomy["categories"]["gourmet"],
            created_by_user_id=admin_user,
            updated_by_user_id=admin_user,
        )
        tenjin_culture = Spot(
            title="美術館さんぽ",
            slug="art-walk",
            summary="福岡市美術館周辺を楽しめる文化散策",
            description="大濠公園と美術館を一緒に楽しめます。",
            address="福岡市中央区大濠公園",
            latitude=33.5851,
            longitude=130.3763,
            publication_status="published",
            area_id=taxonomy["areas"]["tenjin"],
            category_id=taxonomy["categories"]["culture"],
            created_by_user_id=admin_user,
            updated_by_user_id=admin_user,
        )
        draft_spot = Spot(
            title="非公開スポット",
            slug="draft-spot",
            summary="公開前",
            description="まだ公開されていません。",
            address="福岡市中央区",
            latitude=33.5901,
            longitude=130.3958,
            publication_status="draft",
            area_id=taxonomy["areas"]["tenjin"],
            category_id=taxonomy["categories"]["culture"],
            created_by_user_id=admin_user,
            updated_by_user_id=admin_user,
        )
        db.session.add_all([hakata_gourmet, tenjin_culture, draft_spot])
        db.session.flush()

        image = SpotImage(
            spot_id=hakata_gourmet.id,
            storage_key="seed/hakata-demo.svg",
            alt_text="博多の屋台イメージ",
            caption="Photo: Test Author / Wikimedia Commons / CC BY-SA 4.0",
            source_url="https://example.com/source",
            license_url="https://creativecommons.org/licenses/by-sa/4.0/",
            is_primary=True,
            sort_order=0,
            mime_type="image/svg+xml",
        )
        db.session.add(image)
        db.session.commit()
        return {
            "published": [hakata_gourmet.id, tenjin_culture.id],
            "draft": draft_spot.id,
            "detail_slug": hakata_gourmet.slug,
        }


@pytest.fixture()
def svg_upload():
    return (io.BytesIO(make_svg_bytes("Canal City")), "canal-city.svg")
