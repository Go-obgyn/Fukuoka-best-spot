from ..extensions import db
from .mixins import TimestampMixin
from .spot_image import SpotImage


class Spot(TimestampMixin, db.Model):
    __tablename__ = "spots"

    id = db.Column(db.Integer, primary_key=True)
    area_id = db.Column(db.Integer, db.ForeignKey("areas.id"), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=False)
    created_by_user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    updated_by_user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    slug = db.Column(db.String(180), nullable=False, unique=True)
    title = db.Column(db.String(180), nullable=False)
    summary = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    address = db.Column(db.String(255), nullable=False)
    latitude = db.Column(db.Numeric(10, 7), nullable=False)
    longitude = db.Column(db.Numeric(10, 7), nullable=False)
    official_url = db.Column(db.String(255))
    business_hours = db.Column(db.String(255))
    publication_status = db.Column(db.String(32), nullable=False, default="draft")
    published_at = db.Column(db.DateTime(timezone=True))
    is_featured = db.Column(db.Boolean, nullable=False, default=False)
    featured_rank = db.Column(db.Integer)

    area = db.relationship("Area", back_populates="spots")
    category = db.relationship("Category", back_populates="spots")
    created_by = db.relationship(
        "User",
        back_populates="created_spots",
        foreign_keys=[created_by_user_id],
    )
    updated_by = db.relationship(
        "User",
        back_populates="updated_spots",
        foreign_keys=[updated_by_user_id],
    )
    images = db.relationship(
        "SpotImage",
        back_populates="spot",
        cascade="all, delete-orphan",
        order_by="SpotImage.sort_order.asc()",
    )

    @property
    def primary_image(self):
        return next((image for image in self.images if image.is_primary), self.images[0] if self.images else None)

    def add_image(
        self,
        storage_key: str,
        alt_text: str,
        mime_type: str | None = None,
        byte_size: int | None = None,
        is_primary: bool = False,
    ):
        if is_primary:
            for image in self.images:
                image.is_primary = False

        image = SpotImage(
            storage_key=storage_key,
            alt_text=alt_text,
            mime_type=mime_type,
            byte_size=byte_size,
            sort_order=len(self.images),
            is_primary=is_primary or not self.images,
        )
        self.images.append(image)
        return image
