from dataclasses import dataclass, field

SUPPORTED_AUDIO_FORMATS = {
    "audio/mpeg",
    "audio/wav",
}
MAX_AUDIO_SIZE_MB = 25

@dataclass
class AudioFile:
    filename: str
    content_type: str
    size_bytes: int
    content: bytes = field(repr=False)

    @property
    def size_mb(self) -> float:
        return self.size_bytes / (1024 * 1024)

    @property
    def is_valid_format(self) -> bool:
        return self.content_type in SUPPORTED_AUDIO_FORMATS

    @property
    def is_valid_size(self) -> bool:
        return self.size_mb <= MAX_AUDIO_SIZE_MB
