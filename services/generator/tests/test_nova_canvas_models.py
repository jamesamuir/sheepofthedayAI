import pytest

from sheep_generator.bedrock.nova_canvas_models import (
    NOVA_CANVAS_MAX_SEED,
    build_text_image_request,
)


def test_build_text_image_request_has_nova_canvas_shape() -> None:
    request = build_text_image_request("a cozy sheep in a meadow", seed=123)

    assert request == {
        "taskType": "TEXT_IMAGE",
        "textToImageParams": {
            "text": "a cozy sheep in a meadow",
        },
        "imageGenerationConfig": {
            "quality": "standard",
            "width": 1024,
            "height": 1024,
            "numberOfImages": 1,
            "seed": 123,
        },
    }


def test_build_text_image_request_rejects_empty_prompt() -> None:
    with pytest.raises(ValueError, match="prompt must not be empty"):
        build_text_image_request("   ", seed=123)


def test_build_text_image_request_rejects_seed_outside_nova_range() -> None:
    with pytest.raises(ValueError, match="seed must be between"):
        build_text_image_request("a cozy sheep", seed=-1)

    with pytest.raises(ValueError, match="seed must be between"):
        build_text_image_request("a cozy sheep", seed=NOVA_CANVAS_MAX_SEED + 1)
