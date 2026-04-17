from __future__ import annotations

import mimetypes
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import create_app
from app.extensions import db
from app.models import Area, Category, Spot, User
from scripts.seed_master import seed_master_data


DEMO_SPOTS = [
    {
        "slug": "canal-city-hakata",
        "title": "キャナルシティ博多",
        "summary": "買い物と噴水ショーを楽しめる大型複合施設",
        "description": "ショッピング、飲食、イベントをまとめて楽しめる福岡定番スポットです。",
        "address": "福岡市博多区住吉1-2-22",
        "latitude": 33.5898,
        "longitude": 130.4107,
        "official_url": "https://canalcity.co.jp/",
        "business_hours": "10:00-21:00",
        "area_slug": "hakata",
        "category_slug": "shopping",
        "is_featured": True,
        "image": {
            "source_filename": "Dancing fountains, Canal City, Fukuoka, Japan.jpg",
            "local_filename": "canal-city-hakata.jpg",
            "alt_text": "キャナルシティ博多の噴水ショー",
            "caption": "Photo: OKJaguar / Wikimedia Commons / CC BY-SA 4.0",
            "source_url": "https://commons.wikimedia.org/wiki/File:Dancing_fountains,_Canal_City,_Fukuoka,_Japan.jpg",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
    },
    {
        "slug": "ohori-park",
        "title": "大濠公園",
        "summary": "水辺の散策が気持ちいい福岡市中心部の定番公園",
        "description": "ジョギングや散歩、ボート、周辺の美術館めぐりまで楽しめます。",
        "address": "福岡市中央区大濠公園1-2",
        "latitude": 33.5864,
        "longitude": 130.3764,
        "official_url": "https://www.ohorikouen.jp/",
        "business_hours": "24時間",
        "area_slug": "ohori",
        "category_slug": "landmark",
        "is_featured": True,
        "image": {
            "source_filename": "View of Kamoshima Island and Kangetsubashi Bridge from Ayameshima Island of Ohori Park.JPG",
            "local_filename": "ohori-park.jpg",
            "alt_text": "大濠公園の鴨島と観月橋",
            "caption": "Photo: Yoshipikpik / Wikimedia Commons / CC BY-SA 4.0",
            "source_url": "https://commons.wikimedia.org/wiki/File:View_of_Kamoshima_Island_and_Kangetsubashi_Bridge_from_Ayameshima_Island_of_Ohori_Park.JPG",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
    },
    {
        "slug": "kushida-shrine",
        "title": "櫛田神社",
        "summary": "博多祇園山笠で知られる歴史スポット",
        "description": "博多の歴史を感じながら参拝できる街なかの神社です。",
        "address": "福岡市博多区上川端町1-41",
        "latitude": 33.5935,
        "longitude": 130.4073,
        "official_url": "https://www.hakatayamakasa.com/",
        "business_hours": "4:00-22:00",
        "area_slug": "hakata",
        "category_slug": "culture",
        "is_featured": False,
        "image": {
            "source_filename": "Haiden of Kushida Shrine 20230329.jpg",
            "local_filename": "kushida-shrine.jpg",
            "alt_text": "櫛田神社の拝殿",
            "caption": "Photo: そらみみ / Wikimedia Commons / CC BY-SA 4.0",
            "source_url": "https://commons.wikimedia.org/wiki/File:Haiden_of_Kushida_Shrine_20230329.jpg",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
    },
]


def write_demo_svg(upload_root: str, filename: str, title: str, subtitle: str) -> str:
    target_dir = Path(upload_root) / "seed"
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / filename
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FF385C" />
      <stop offset="100%" stop-color="#460479" />
    </linearGradient>
  </defs>
  <rect width="1200" height="800" fill="url(#bg)" />
  <rect x="70" y="70" width="1060" height="660" rx="36" fill="#ffffff" opacity="0.16" />
  <text x="90" y="320" fill="#ffffff" font-size="72" font-family="Arial, Helvetica, sans-serif">{title}</text>
  <text x="90" y="410" fill="#ffffff" font-size="36" font-family="Arial, Helvetica, sans-serif">{subtitle}</text>
</svg>"""
    target_path.write_text(svg, encoding="utf-8")
    return f"seed/{filename}"


def download_demo_photo(upload_root: str, source_filename: str, target_filename: str, width: int = 1920):
    target_dir = Path(upload_root) / "seed"
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / target_filename
    if target_path.exists():
        mime_type = mimetypes.guess_type(target_path.name)[0] or "image/jpeg"
        return f"seed/{target_filename}", mime_type

    encoded_name = quote(source_filename, safe="")
    source_url = f"https://commons.wikimedia.org/wiki/Special:FilePath/{encoded_name}?width={width}"
    request = Request(source_url, headers={"User-Agent": "FukuokaBestSpotDemoSeeder/1.0"})

    with urlopen(request, timeout=30) as response:
        target_path.write_bytes(response.read())

    mime_type = response.headers.get_content_type() or mimetypes.guess_type(target_path.name)[0] or "image/jpeg"
    return f"seed/{target_filename}", mime_type


def upsert_demo_spot(app, admin: User, item: dict):
    area = Area.query.filter_by(slug=item["area_slug"]).one()
    category = Category.query.filter_by(slug=item["category_slug"]).one()
    spot = Spot.query.filter_by(slug=item["slug"]).first()
    if not spot:
        spot = Spot(slug=item["slug"], created_by_user_id=admin.id, updated_by_user_id=admin.id)
        db.session.add(spot)

    spot.title = item["title"]
    spot.summary = item["summary"]
    spot.description = item["description"]
    spot.address = item["address"]
    spot.latitude = item["latitude"]
    spot.longitude = item["longitude"]
    spot.official_url = item["official_url"]
    spot.business_hours = item["business_hours"]
    spot.area_id = area.id
    spot.category_id = category.id
    spot.publication_status = "published"
    spot.is_featured = item["is_featured"]
    spot.updated_by_user_id = admin.id

    caption = None
    source_url = None
    license_url = None
    try:
        storage_key, mime_type = download_demo_photo(
            app.config["UPLOAD_ROOT"],
            item["image"]["source_filename"],
            item["image"]["local_filename"],
        )
        alt_text = item["image"]["alt_text"]
        caption = item["image"]["caption"]
        source_url = item["image"]["source_url"]
        license_url = item["image"]["license_url"]
    except (HTTPError, URLError, TimeoutError) as exc:
        print(f"Warning: failed to download demo image for {item['slug']}: {exc}. Falling back to SVG.")
        storage_key = write_demo_svg(app.config["UPLOAD_ROOT"], f"{item['slug']}.svg", item["title"], item["summary"])
        mime_type = "image/svg+xml"
        alt_text = f"{item['title']} のデモ画像"

    if not spot.images:
        image = spot.add_image(
            storage_key=storage_key,
            alt_text=alt_text,
            mime_type=mime_type,
            is_primary=True,
        )
    else:
        image = spot.primary_image or spot.images[0]
        image.storage_key = storage_key
        image.alt_text = alt_text
        image.mime_type = mime_type

    image.caption = caption
    image.source_url = source_url
    image.license_url = license_url


def main():
    app = create_app()
    with app.app_context():
        admin = seed_master_data(app)
        for item in DEMO_SPOTS:
            upsert_demo_spot(app, admin, item)
        db.session.commit()
        print("Demo seed completed.")


if __name__ == "__main__":
    main()
