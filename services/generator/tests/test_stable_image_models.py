import pytest

from sheep_generator.bedrock.stable_image_models import (
    STABLE_IMAGE_MAX_SEED,
    build_text_image_request,
)


def test_build_text_image_request_has_stable_image_shape() -> None:
    request = build_text_image_request("a cozy sheep in a meadow", seed=123)

    assert request == {
        "prompt": "a cozy sheep in a meadow",
        "aspect_ratio": "1:1",
        "seed": 123,
        "output_format": "png"
    }


def test_build_text_image_request_rejects_empty_prompt() -> None:
    with pytest.raises(ValueError, match="prompt must not be empty"):
        build_text_image_request("   ", seed=123)


def test_build_text_image_request_rejects_seed_outside_range() -> None:
    with pytest.raises(ValueError, match="seed must be between"):
        build_text_image_request("a cozy sheep", seed=-1)

    with pytest.raises(ValueError, match="seed must be between"):
        build_text_image_request("a cozy sheep", seed=STABLE_IMAGE_MAX_SEED + 1)
