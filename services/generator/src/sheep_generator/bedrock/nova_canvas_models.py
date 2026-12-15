from dataclasses import dataclass
from typing import Any, Literal

NOVA_CANVAS_MODEL_ID = "amazon.nova-canvas-v1:0"
NOVA_CANVAS_MAX_SEED = 2_147_483_646


@dataclass(frozen=True)
class TextToImageParams:
    text: str


@dataclass(frozen=True)
class ImageGenerationConfig:
    quality: Literal["standard", "premium"] = "standard"
    width: int = 1024
    height: int = 1024
    numberOfImages: int = 1
    seed: int = 0


@dataclass(frozen=True)
class NovaCanvasTextImageRequest:
    textToImageParams: TextToImageParams
    imageGenerationConfig: ImageGenerationConfig
    taskType: Literal["TEXT_IMAGE"] = "TEXT_IMAGE"


def build_text_image_request(prompt: str, seed: int) -> dict[str, Any]:
    if not prompt.strip():
        raise ValueError("prompt must not be empty")

    if seed < 0 or seed > NOVA_CANVAS_MAX_SEED:
        raise ValueError("seed must be between 0 and 2147483646")

    request = NovaCanvasTextImageRequest(
        textToImageParams=TextToImageParams(text=prompt),
        imageGenerationConfig=ImageGenerationConfig(seed=seed),
    )

    return {
        "taskType": request.taskType,
        "textToImageParams": {
            "text": request.textToImageParams.text,
        },
        "imageGenerationConfig": {
            "quality": request.imageGenerationConfig.quality,
            "width": request.imageGenerationConfig.width,
            "height": request.imageGenerationConfig.height,
            "numberOfImages": request.imageGenerationConfig.numberOfImages,
            "seed": request.imageGenerationConfig.seed,
        },
    }
