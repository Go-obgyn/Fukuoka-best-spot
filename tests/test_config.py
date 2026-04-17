from pathlib import Path

from app import create_app


def test_relative_upload_root_is_resolved_from_repo_base():
    app = create_app({"UPLOAD_ROOT": "app/uploads"})

    expected = Path(__file__).resolve().parents[1] / "app" / "uploads"
    assert Path(app.config["UPLOAD_ROOT"]) == expected
