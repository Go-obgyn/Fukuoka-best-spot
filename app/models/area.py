from ..extensions import db
from .mixins import TimestampMixin


class Area(TimestampMixin, db.Model):
    __tablename__ = "areas"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(120), nullable=False, unique=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    sort_order = db.Column(db.Integer, nullable=False, default=0)
    is_active = db.Column(db.Boolean, nullable=False, default=True)

    spots = db.relationship("Spot", back_populates="area")
