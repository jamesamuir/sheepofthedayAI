from typing import Any

FLUX_KLEIN_MAX_SEED = 2_147_483_646
CLOUDFLARE_FLUX_KLEIN_MODEL_ID = "@cf/black-forest-labs/flux-2-klein-4b"

def build_flux_klein_request(prompt, seed) -> dict[str, Any]:
    if not prompt.strip():
        raise ValueError("prompt must not be empty")

    if seed < 0 or seed > FLUX_KLEIN_MAX_SEED:
        raise ValueError("seed must be between 0 and 2147483646")

    return {
        "prompt": prompt,
        "width": "1024",
        "height": "1024",
        "seed": str(seed)        
    }

