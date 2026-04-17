from pathlib import Path
from uuid import uuid4

from werkzeug.utils import secure_filename

from .base import ImageStorage


class LocalImageStorage(ImageStorage):
    def __init__(self, upload_root: str):
        self.upload_root = Path(upload_root)
        self.upload_root.mkdir(parents=True, exist_ok=True)

    def save(self, file_storage, folder: str = "spots") -> dict:
        filename = secure_filename(file_storage.filename or f"{uuid4().hex}.bin")
        target_folder = self.upload_root / folder
        target_folder.mkdir(parents=True, exist_ok=True)
        storage_name = f"{uuid4().hex}-{filename}"
        target_path = target_folder / storage_name
        file_storage.save(target_path)
        return {
            "storage_key": str(Path(folder) / storage_name).replace("\\", "/"),
            "mime_type": file_storage.mimetype,
            "byte_size": target_path.stat().st_size,
        }
