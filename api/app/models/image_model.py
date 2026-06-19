from dataclasses import dataclass, field

SUPPORTED_IMAGE_FORMATS = {
    "image/jpg",
    "image/png",
}
MAX_IMAGE_SIZE_MB = 10


@dataclass
class ImageFile:
    filename: str
    content_type: str
    size_bytes: int
    content: bytes = field(repr=False)

    @property
    def size_mb(self) -> float:
        return self.size_bytes / (1024 * 1024)

    @property
    def is_valid_format(self) -> bool:
        return self.content_type in SUPPORTED_IMAGE_FORMATS

    @property
    def is_valid_size(self) -> bool:
        return self.size_mb <= MAX_IMAGE_SIZE_MB

