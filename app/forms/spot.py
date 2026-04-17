from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, MultipleFileField
from wtforms import DecimalField, SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, Optional, URL

from ..models import Area, Category


PUBLICATION_CHOICES = [
    ("draft", "下書き"),
    ("published", "公開"),
    ("archived", "アーカイブ"),
]


class SpotForm(FlaskForm):
    title = StringField("スポット名", validators=[DataRequired(), Length(max=180)])
    summary = StringField("短い説明", validators=[DataRequired(), Length(max=255)])
    description = TextAreaField("詳細説明", validators=[DataRequired()])
    address = StringField("住所", validators=[DataRequired(), Length(max=255)])
    area_id = SelectField("エリア", coerce=int, validators=[DataRequired()])
    category_id = SelectField("カテゴリ", coerce=int, validators=[DataRequired()])
    latitude = DecimalField("緯度", validators=[DataRequired()], places=7)
    longitude = DecimalField("経度", validators=[DataRequired()], places=7)
    official_url = StringField("公式URL", validators=[Optional(), URL()])
    business_hours = StringField("営業時間", validators=[Optional(), Length(max=255)])
    publication_status = SelectField(
        "公開状態",
        choices=PUBLICATION_CHOICES,
        validators=[DataRequired()],
    )
    images = MultipleFileField(
        "画像アップロード",
        validators=[FileAllowed(["jpg", "jpeg", "png", "webp", "svg"], "画像ファイルを選択してください。")],
    )
    submit = SubmitField("保存する")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.area_id.choices = [(area.id, area.name) for area in Area.query.filter_by(is_active=True).order_by(Area.sort_order, Area.name)]
        self.category_id.choices = [
            (category.id, category.name)
            for category in Category.query.filter_by(is_active=True).order_by(Category.sort_order, Category.name)
        ]
