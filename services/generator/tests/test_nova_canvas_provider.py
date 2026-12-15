import json
from io import BytesIO
from typing import Any

import pytest

from sheep_generator.bedrock.nova_canvas_provider import BedrockNovaCanvasProvider

MOCK_IMAGE = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="

class MockNovaBedRockClient:

    def __init__(self, images: list[str] | None = None) -> None:
        self.model_id = None
        self.body = None
        self.images = images if images is not None else [MOCK_IMAGE]

    def invoke_model(self, *, modelId: str, body: str) -> dict[str, Any]:

        self.model_id = modelId
        self.body = body


        response_body = {
            "images": self.images
        }
        response_json = json.dumps(response_body)
        response_bytes = response_json.encode('utf-8')
        body_stream = BytesIO(response_bytes)
        return {"body": body_stream}


def test_bedrock_image_provider_returns_image_metadata() -> None: 
    client = MockNovaBedRockClient()
    provider = BedrockNovaCanvasProvider(client)
    image = provider.generate("a cozy sheep")

    assert image.content.startswith(b"\x89PNG\r\n\x1a\n")
    assert image.content_type == "image/png"
    assert image.provider_name == "amazon-bedrock"
    assert image.model == "amazon.nova-canvas-v1:0"
    assert image.width == 1024
    assert image.height == 1024

    request = json.loads(client.body)

    assert client.model_id == "amazon.nova-canvas-v1:0"
    assert request["taskType"] == "TEXT_IMAGE"
    assert request["textToImageParams"]["text"] == "a cozy sheep"



def test_mock_provider_rejects_empty_prompt() -> None:
    client = MockNovaBedRockClient()
    provider = BedrockNovaCanvasProvider(client)

    with pytest.raises(ValueError, match="prompt must not be empty"):
        provider.generate('                 ')

def test_bedrock_image_provider_rejects_response_without_images() -> None:
    client = MockNovaBedRockClient(images=[])
    provider = BedrockNovaCanvasProvider(client)

    with pytest.raises(ValueError, match="no images"):
        provider.generate("a cozy sheep")