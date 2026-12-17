import base64
import json
import random

from sheep_generator.bedrock.stable_image_models import (
    STABLE_IMAGE_CORE_MODEL_ID,
    build_text_image_request,
)
from sheep_generator.providers import GeneratedImage


class BedrockStableImageProvider:
    def __init__(self, client, model_id: str = STABLE_IMAGE_CORE_MODEL_ID) -> None:
        self.client = client
        self.model_id = model_id

    def generate(self, prompt: str) -> GeneratedImage:
        # Validate prompt not empty
        if not prompt.strip():
            raise ValueError("prompt must not be empty")

        # Generate the seed
        seed = random.randint(0, 858993460)

        # Generate the stable image request dict
        stable_image_request = build_text_image_request(prompt=prompt, seed=seed)

        # Convert the request dict to JSON string
        request = json.dumps(stable_image_request)

        # Invoke the model with the request.
        response = self.client.invoke_model(modelId=self.model_id, body=request)

        # Decode the response body.
        model_response = json.loads(response["body"].read())

        # Extract the image data.
        images = model_response["images"]
        if not images:
            raise ValueError("Stable Image returned no images")
        
        base64_image_data = images[0]

        image_data = base64.b64decode(base64_image_data)

        return GeneratedImage(
            content=image_data,
            content_type="image/png",
            provider_name="amazon-bedrock",
            model=self.model_id,
            width=1024,
            height=1024,
        )





    

