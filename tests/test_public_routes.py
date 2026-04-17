from app.models import Spot


def test_homepage_renders_featured_spots(client, published_spots):
    response = client.get("/")

    assert response.status_code == 200
    assert "福岡市の観光スポット".encode("utf-8") in response.data
    assert "屋台めぐり".encode("utf-8") in response.data
    assert "美術館さんぽ".encode("utf-8") in response.data


def test_spot_list_filters_by_area_and_category(client, published_spots):
    response = client.get("/spots/?area=hakata&category=gourmet")

    assert response.status_code == 200
    assert "屋台めぐり".encode("utf-8") in response.data
    assert "美術館さんぽ".encode("utf-8") not in response.data
    assert "非公開スポット".encode("utf-8") not in response.data


def test_spot_detail_renders_map_and_gallery(client, published_spots):
    response = client.get("/spots/yatai-meguri/")

    assert response.status_code == 200
    assert b'data-map-root="spot-detail-map"' in response.data
    assert "博多の屋台イメージ".encode("utf-8") in response.data
    assert "Photo: Test Author / Wikimedia Commons / CC BY-SA 4.0".encode("utf-8") in response.data
    assert b"https://example.com/source" in response.data
    assert b"https://creativecommons.org/licenses/by-sa/4.0/" in response.data
    assert b"https://example.com/yatai" in response.data


def test_unpublished_spot_is_hidden_from_public(client, app, published_spots):
    response = client.get("/spots/draft-spot/")

    assert response.status_code == 404

    with app.app_context():
        assert Spot.query.filter_by(slug="draft-spot").one()
