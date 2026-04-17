from abc import ABC, abstractmethod


class ImageStorage(ABC):
    @abstractmethod
    def save(self, file_storage, folder: str = "spots") -> dict:
        raise NotImplementedError
