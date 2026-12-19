from sheep_generator.cloudflare.flux_klein_provider import FluxKleinImageProvider
from sheep_generator.providers import ImageProvider, MockImageProvider


def create_image_provider(name: str, client=None) -> ImageProvider:
    if name != "mock" and name != "flux-klein":
        raise ValueError("name must be 'mock' or 'flux-klein'")

    if (name == 'mock'):
        return MockImageProvider()

    if (name == 'flux-klein'):
        return FluxKleinImageProvider(client)
        
