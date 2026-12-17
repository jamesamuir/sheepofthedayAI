from sheep_generator.bedrock.stable_image_provider import BedrockStableImageProvider
from sheep_generator.providers import ImageProvider, MockImageProvider


def create_image_provider(name: str, client=None) -> ImageProvider:
    if name != "mock" and name != "bedrock-stable-image":
        raise ValueError("name must be 'mock' or 'bedrock-stable-image'")

    if (name == 'mock'):
        return MockImageProvider()

    if (name == 'bedrock-stable-image'):
        return BedrockStableImageProvider(client)
        
