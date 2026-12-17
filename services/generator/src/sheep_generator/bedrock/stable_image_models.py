from typing import Any

STABLE_IMAGE_CORE_MODEL_ID = "stability.stable-image-core-v1:1"
STABLE_IMAGE_MAX_SEED = 2_147_483_646

def build_text_image_request(prompt: str, seed: int) -> dict[str, Any]:
    if not prompt.strip():
        raise ValueError("prompt must not be empty")

    if seed < 0 or seed > STABLE_IMAGE_MAX_SEED:
        raise ValueError("seed must be between 0 and 2147483646")

    return {
        "prompt": prompt,
        "aspect_ratio": "1:1",
        "seed": seed,
        "output_format": "png"
    }
