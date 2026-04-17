from ..extensions import db
from .mixins import TimestampMixin


class SpotImage(TimestampMixin, db.Model):
    __tablename__ = "spot_images"

    id = db.Column(db.Integer, primary_key=True)
    spot_id = db.Column(db.Integer, db.ForeignKey("spots.id"), nullable=False)
    storage_key = db.Column(db.String(255), nullable=False)
    alt_text = db.Column(db.String(255), nullable=False)
    caption = db.Column(db.String(255))
    source_url = db.Column(db.String(500))
    license_url = db.Column(db.String(500))
    sort_order = db.Column(db.Integer, nullable=False, default=0)
    is_primary = db.Column(db.Boolean, nullable=False, default=False)
    width = db.Column(db.Integer)
    height = db.Column(db.Integer)
    mime_type = db.Column(db.String(120))
    byte_size = db.Column(db.Integer)

    spot = db.relationship("Spot", back_populates="images")
