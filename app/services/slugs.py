import re
import unicodedata

from sqlalchemy import select

from ..extensions import db


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKC", value).strip().lower()
    normalized = re.sub(r"[^\w\s-]", "", normalized)
    normalized = re.sub(r"[\s_]+", "-", normalized)
    normalized = re.sub(r"-{2,}", "-", normalized)
    return normalized.strip("-")


def unique_slug(model, value: str, current_id: int | None = None) -> str:
    base = slugify(value) or "spot"
    candidate = base
    suffix = 2

    while True:
        statement = select(model.id).where(model.slug == candidate)
        if current_id is not None:
            statement = statement.where(model.id != current_id)

        existing_id = db.session.execute(statement).scalar_one_or_none()
        if existing_id is None:
            return candidate

        candidate = f"{base}-{suffix}"
        suffix += 1
