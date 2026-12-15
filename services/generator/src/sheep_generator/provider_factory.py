from sheep_generator.bedrock.nova_canvas_provider import BedrockNovaCanvasProvider
from sheep_generator.providers import ImageProvider, MockImageProvider


def create_image_provider(name: str, client=None) -> ImageProvider:
    if name != "mock" and name != "bedrock-nova-canvas":
        raise ValueError("name must be 'mock' or 'bedrock-nova-canvas'")

    if (name == 'mock'):
        return MockImageProvider()

    if (name == 'bedrock-nova-canvas'):
        return BedrockNovaCanvasProvider(client)
        
