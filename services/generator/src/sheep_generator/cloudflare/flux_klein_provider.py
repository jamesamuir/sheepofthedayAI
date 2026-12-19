import base64
import os
import random

import requests

from sheep_generator.cloudflare.flux_klein_models import (
    CLOUDFLARE_FLUX_KLEIN_MODEL_ID,
    build_flux_klein_request,
)
from sheep_generator.providers import GeneratedImage


class FluxKleinImageProvider:
    def __init__(self, client: requests.Session, model_id: str = CLOUDFLARE_FLUX_KLEIN_MODEL_ID) -> None:
        self.client = client
        self.model_id = model_id
        self.account_id = os.environ.get("CLOUDFLARE_ACCOUNT_ID")
        self.api_token = os.environ.get("CLOUDFLARE_API_TOKEN")

    def generate(self, prompt: str) -> GeneratedImage:
        # Validate prompt not empty
        if not prompt.strip():
            raise ValueError("prompt must not be empty")

        # Generate the seed
        seed = random.randint(0, 858993460)

        # Generate the stable image request dict
        klein_image_request = build_flux_klein_request(prompt=prompt, seed=seed)

        # Convert the request dict to JSON string
        #request = json.dumps(klein_image_request)

        # Build the API request
       

        url = f"https://api.cloudflare.com/client/v4/accounts/{self.account_id}/ai/run/{self.model_id}"

        # Do NOT set 'Content-Type': 'multipart/form-data' manually
        headers = {
            "Authorization": f"Bearer {self.api_token}"
        }

        # Convert request to appropriate files shape
        files = {name: (None, value) for name, value in klein_image_request.items()}

        # Call the cloudflare klein endpoint
        response = self.client.post(url=url, files=files, headers=headers, timeout=60)

        response.raise_for_status()

        # Extract the image data.       
        payload = response.json()

        base64_image_data = payload["result"].get("image")

        if not base64_image_data or len(base64_image_data) == 0:
            raise ValueError("Flux Klein returned no images")

        image_data = base64.b64decode(base64_image_data)

        return GeneratedImage(
            content=image_data,
            content_type="image/png",
            provider_name="flux-klein",
            model=self.model_id,
            width=1024,
            height=1024,
        )





    

