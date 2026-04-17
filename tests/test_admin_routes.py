from app.extensions import db
from app.models import Spot


def test_admin_can_create_spot_with_image(logged_in_client, app, taxonomy, svg_upload):
    response = logged_in_client.post(
        "/admin/spots/new/",
        data={
            "title": "キャナルシティ博多",
            "summary": "買い物と噴水ショーを楽しめる複合施設",
            "description": "福岡観光の定番スポットです。",
            "address": "福岡市博多区住吉1-2",
            "area_id": str(taxonomy["areas"]["hakata"]),
            "category_id": str(taxonomy["categories"]["culture"]),
            "latitude": "33.5898",
            "longitude": "130.4107",
            "official_url": "https://canalcity.co.jp/",
            "business_hours": "10:00-21:00",
            "publication_status": "published",
            "images": [svg_upload],
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert "スポットを登録しました".encode("utf-8") in response.data
    assert "キャナルシティ博多".encode("utf-8") in response.data

    with app.app_context():
        spot = Spot.query.filter_by(title="キャナルシティ博多").one()
        assert spot.images
        assert spot.images[0].alt_text == "キャナルシティ博多"
        assert spot.images[0].is_primary is True


def test_admin_can_edit_spot_and_update_image_metadata(
    logged_in_client, app, admin_user, taxonomy
):
    with app.app_context():
        spot = Spot(
            title="福岡タワー",
            slug="fukuoka-tower",
            summary="海辺のランドマーク",
            description="展望室から福岡の街を一望できます。",
            address="福岡市早良区百道浜2-3-26",
            latitude=33.5931,
            longitude=130.3519,
            area_id=taxonomy["areas"]["tenjin"],
            category_id=taxonomy["categories"]["culture"],
            publication_status="draft",
            created_by_user_id=admin_user,
            updated_by_user_id=admin_user,
        )
        db.session.add(spot)
        db.session.flush()
        spot.add_image(
            storage_key="uploads/fukuoka-tower.svg",
            alt_text="旧 alt",
            mime_type="image/svg+xml",
            is_primary=True,
        )
        db.session.commit()
        spot_id = spot.id
        image_id = spot.images[0].id

    response = logged_in_client.post(
        f"/admin/spots/{spot_id}/edit/",
        data={
            "title": "福岡タワー",
            "summary": "夕景も楽しめるランドマーク",
            "description": "展望室から福岡の街を一望できます。",
            "address": "福岡市早良区百道浜2-3-26",
            "area_id": str(taxonomy["areas"]["tenjin"]),
            "category_id": str(taxonomy["categories"]["culture"]),
            "latitude": "33.5931",
            "longitude": "130.3519",
            "official_url": "https://example.com/fukuoka-tower",
            "business_hours": "09:30-22:00",
            "publication_status": "published",
            f"image_alt_{image_id}": "夕景の福岡タワー",
            "primary_image_id": str(image_id),
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert "スポットを更新しました".encode("utf-8") in response.data

    with app.app_context():
        spot = db.session.get(Spot, spot_id)
        assert spot.summary == "夕景も楽しめるランドマーク"
        assert spot.publication_status == "published"
        assert spot.images[0].alt_text == "夕景の福岡タワー"


def test_admin_create_generates_unique_slug_for_duplicate_titles(
    logged_in_client, app, taxonomy
):
    first_payload = {
        "title": "Canal City Hakata",
        "summary": "最初の登録",
        "description": "最初の説明です。",
        "address": "福岡市博多区住吉1-2",
        "area_id": str(taxonomy["areas"]["hakata"]),
        "category_id": str(taxonomy["categories"]["culture"]),
        "latitude": "33.5898",
        "longitude": "130.4107",
        "publication_status": "published",
    }

    second_payload = {
        **first_payload,
        "summary": "二件目の登録",
        "description": "二件目の説明です。",
        "address": "福岡市博多区住吉2-2",
    }

    first_response = logged_in_client.post(
        "/admin/spots/new/",
        data=first_payload,
        follow_redirects=True,
    )
    second_response = logged_in_client.post(
        "/admin/spots/new/",
        data=second_payload,
        follow_redirects=True,
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 200

    with app.app_context():
        spots = Spot.query.filter_by(title="Canal City Hakata").order_by(Spot.id.asc()).all()
        assert len(spots) == 2
        assert spots[0].slug == "canal-city-hakata"
        assert spots[1].slug == "canal-city-hakata-2"
