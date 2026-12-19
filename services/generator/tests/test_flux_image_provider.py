from typing import Any

import pytest

from sheep_generator.cloudflare.flux_klein_provider import FluxKleinImageProvider

MOCK_IMAGE = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="

class FakeCloudflareClient:

    def post(self, url: str, headers: object, files: Any, timeout: int):
        self.url = url
        self.headers = headers
        self.files = files
        self.timeout = timeout

        return FakeCloudFlareResponse()

class FakeCloudFlareResponse:
    content = b"..."

    def raise_for_status(self):
        pass

    def json(self):
        return {
            "success": True,
            "result": {
                "image": MOCK_IMAGE
            }
        }



def test_flux_klein_image_provider_returns_image_metadata() -> None: 
    client = FakeCloudflareClient()
    provider = FluxKleinImageProvider(client)
    image = provider.generate("a cozy sheep")

    assert image.content.startswith(b"\x89PNG\r\n\x1a\n")
    assert image.content_type == "image/png"
    assert image.provider_name == "flux-klein"
    assert image.model == "@cf/black-forest-labs/flux-2-klein-4b"
    assert image.width == 1024
    assert image.height == 1024

    assert client.url.endswith("/ai/run/@cf/black-forest-labs/flux-2-klein-4b")
    assert client.headers["Authorization"].startswith("Bearer ")
    assert client.files["prompt"] == (None, "a cozy sheep")
    assert client.files["width"] == (None, "1024")
    assert client.files["height"] == (None, "1024")
    assert client.timeout == 60



def test_mock_provider_rejects_empty_prompt() -> None:
    client = FakeCloudflareClient()
    provider = FluxKleinImageProvider(client)

    with pytest.raises(ValueError, match="prompt must not be empty"):
        provider.generate('                 ')

