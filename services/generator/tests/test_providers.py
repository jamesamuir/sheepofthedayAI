import pytest

from sheep_generator.providers import MockImageProvider


def test_mock_image_provider_returns_image_metadata() -> None:
    provider = MockImageProvider()
    image = provider.generate("a cozy sheep")

    assert image.content.startswith(b"\x89PNG\r\n\x1a\n")
    assert image.content_type == "image/png"
    assert image.provider_name == "mock"
    assert image.model == "mock-image-v1"
    assert image.width == 1024
    assert image.height == 1024


def test_mock_provider_rejects_empty_prompt() -> None:
    provider = MockImageProvider()

    with pytest.raises(ValueError, match="prompt must not be empty"):
        provider.generate("   ")
