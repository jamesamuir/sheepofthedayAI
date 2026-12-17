import pytest

from sheep_generator.bedrock.stable_image_provider import BedrockStableImageProvider
from sheep_generator.provider_factory import create_image_provider
from sheep_generator.providers import MockImageProvider


def test_create_image_provider_returns_mock_provider() -> None:
    provider = create_image_provider('mock')
    assert isinstance(provider, MockImageProvider)

def test_create_image_provider_returns_stable_image_provider() -> None:
    fake_client = object()
    provider = create_image_provider("bedrock-stable-image", fake_client)
    assert isinstance(provider, BedrockStableImageProvider)

def test_create_image_provider_rejects_unknown_provider() -> None:
    
    with pytest.raises(ValueError, match="name must be"):
        create_image_provider('test')