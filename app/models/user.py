from datetime import datetime, timezone

from werkzeug.security import check_password_hash, generate_password_hash

from ..extensions import db
from .mixins import TimestampMixin


class User(TimestampMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    display_name = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(32), nullable=False, default="admin")
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    last_login_at = db.Column(db.DateTime(timezone=True))

    created_spots = db.relationship(
        "Spot",
        back_populates="created_by",
        foreign_keys="Spot.created_by_user_id",
    )
    updated_spots = db.relationship(
        "Spot",
        back_populates="updated_by",
        foreign_keys="Spot.updated_by_user_id",
    )

    @classmethod
    def create_admin(cls, email: str, password: str, display_name: str):
        user = cls(email=email.lower().strip(), display_name=display_name.strip(), role="admin")
        user.set_password(password)
        return user

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def touch_login(self):
        self.last_login_at = datetime.now(timezone.utc)
