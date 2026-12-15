from base64 import b64decode
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class GeneratedImage:
    content: bytes
    content_type: str
    provider_name: str
    model: str
    width: int
    height: int



    
MOCK_PNG_BYTES = b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR42mP8z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC"
)

class ImageProvider(Protocol):
    def generate(self, prompt: str) -> GeneratedImage:
        """Generate an image for a safe, bounded prompt."""
        ...

class MockImageProvider:
    def generate(self, prompt: str) -> GeneratedImage:
        if not prompt.strip():
            raise ValueError("prompt must not be empty")

        return GeneratedImage(
            content=MOCK_PNG_BYTES,
            content_type="image/png",
            provider_name="mock",
            model="mock-image-v1",
            width=1024,
            height=1024,
        )

