import pytest

from sheep_generator.cloudflare.flux_klein_provider import FluxKleinImageProvider
from sheep_generator.provider_factory import create_image_provider
from sheep_generator.providers import MockImageProvider


def test_create_image_provider_returns_mock_provider() -> None:
    provider = create_image_provider('mock')
    assert isinstance(provider, MockImageProvider)

def test_create_image_provider_returns_flux_image_provider() -> None:
    fake_client = object()
    provider = create_image_provider("flux-klein", fake_client)
    assert isinstance(provider, FluxKleinImageProvider)

def test_create_image_provider_rejects_unknown_provider() -> None:
    
    with pytest.raises(ValueError, match="name must be"):
        create_image_provider('test')